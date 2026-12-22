# -*- coding: utf-8 -*-
import json
import os
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from scripts.vocab import db, service


class KnowQuizTests(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.mkdtemp()
        src = os.path.join(ROOT, 'data', 'vocab_students', '2025001.db')
        self.path = os.path.join(self.td, 't.db')
        if os.path.isfile(src):
            shutil.copy(src, self.path)
            self.conn = db.init_db(self.path)
        else:
            self.conn = db.ensure_ready(self.path)
        self.conn.execute("UPDATE words SET screened=0, screen_due=NULL, screen_at=NULL, know_quiz_due=NULL")
        self.conn.execute("DELETE FROM cards")
        service._meta_set(self.conn, 'know_quiz_day', '')
        service._meta_set(self.conn, 'know_quiz_n', '0')
        service._meta_set(self.conn, 'know_quiz_active', '')
        service._meta_set(self.conn, 'screen_freeze', '0')
        self.conn.commit()

    def tearDown(self):
        try:
            self.conn.close()
        except Exception:
            pass
        shutil.rmtree(self.td, ignore_errors=True)

    def _mark_known_yesterday(self, word_id):
        yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
        due = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat()
        self.conn.execute(
            'UPDATE words SET screened=1, screen_at=?, know_quiz_due=?, screen_due=? WHERE id=?',
            (yesterday, due, due, word_id))
        self.conn.commit()

    def test_same_day_known_not_quizzed(self):
        wid = self.conn.execute('SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 1').fetchone()['id']
        service._mark_know(self.conn, wid)
        self.conn.commit()
        self.assertIsNone(service.pick_know_quiz(self.conn))

    def test_screen_know_not_quizzed_next_day(self):
        wid = self.conn.execute('SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 1').fetchone()['id']
        service._mark_know(self.conn, wid)
        yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
        self.conn.execute('UPDATE words SET screen_at=? WHERE id=?', (yesterday, wid))
        self.conn.commit()
        row = self.conn.execute(
            'SELECT screen_due, know_quiz_due FROM words WHERE id=?', (wid,)).fetchone()
        self.assertEqual(row['know_quiz_due'], row['screen_due'])
        self.assertIsNone(service.pick_know_quiz(self.conn))

    def test_quiz_hides_answer_and_has_four_options(self):
        wid = self.conn.execute('SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 1').fetchone()['id']
        self._mark_known_yesterday(wid)
        quiz = service.pick_know_quiz(self.conn)
        self.assertIsNotNone(quiz)
        self.assertEqual(quiz['word_id'], wid)
        self.assertEqual(len(quiz['options']), 4)
        self.assertEqual(len(set(quiz['options'])), 4)
        self.assertNotIn('gloss', quiz)
        self.assertNotIn('answer', quiz)
        gloss = self.conn.execute('SELECT gloss FROM words WHERE id=?', (wid,)).fetchone()['gloss']
        self.assertIn(gloss, quiz['options'])

    def test_wrong_choice_returns_word_to_learning(self):
        wid = self.conn.execute('SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 1').fetchone()['id']
        self._mark_known_yesterday(wid)
        quiz = service.pick_know_quiz(self.conn)
        gloss = self.conn.execute('SELECT gloss FROM words WHERE id=?', (wid,)).fetchone()['gloss']
        wrong = next(g for g in quiz['options'] if g != gloss)
        res = service.submit_know_quiz(self.conn, wid, wrong)
        self.assertTrue(res['ok'])
        self.assertFalse(res['correct'])
        row = self.conn.execute('SELECT screened, know_quiz_due FROM words WHERE id=?', (wid,)).fetchone()
        self.assertEqual(row['screened'], 3)
        self.assertIsNone(row['know_quiz_due'])

    def test_right_choice_only_passes_this_check(self):
        wid = self.conn.execute('SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 1').fetchone()['id']
        self._mark_known_yesterday(wid)
        quiz = service.pick_know_quiz(self.conn)
        gloss = self.conn.execute('SELECT gloss FROM words WHERE id=?', (wid,)).fetchone()['gloss']
        res = service.submit_know_quiz(self.conn, wid, gloss)
        self.assertTrue(res['correct'])
        row = self.conn.execute(
            'SELECT screened, know_quiz_due FROM words WHERE id=?', (wid,)).fetchone()
        self.assertEqual(row['screened'], 1)
        due = datetime.fromisoformat(row['know_quiz_due'])
        if due.tzinfo is None:
            due = due.replace(tzinfo=timezone.utc)
        delta = due - datetime.now(timezone.utc)
        self.assertGreaterEqual(delta.days, 29)
        self.assertLessEqual(delta.days, 60)

    def test_daily_cap(self):
        ids = [r['id'] for r in self.conn.execute(
            'SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 12')]
        for wid in ids:
            self._mark_known_yesterday(wid)
        n = 0
        while True:
            quiz = service.pick_know_quiz(self.conn)
            if quiz is None:
                break
            gloss = self.conn.execute(
                'SELECT gloss FROM words WHERE id=?', (quiz['word_id'],)).fetchone()['gloss']
            service.submit_know_quiz(self.conn, quiz['word_id'], gloss)
            n += 1
            self.assertLessEqual(n, service.KNOW_QUIZ_PER_DAY + 1)
        self.assertEqual(n, service.KNOW_QUIZ_PER_DAY)

    def _first_head(self):
        return self.conn.execute(
            'SELECT id FROM words WHERE is_head=1 ORDER BY id LIMIT 1').fetchone()['id']

    def _backdate_known(self, word_id):
        yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
        due = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat()
        self.conn.execute(
            'UPDATE words SET screen_at=?, know_quiz_due=? WHERE id=?',
            (yesterday, due, word_id))
        self.conn.commit()

    def test_remember_new_word_leaves_today_and_quizzes_next_day(self):
        wid = self._first_head()
        res = service.do_review(self.conn, wid, 3)
        self.assertTrue(res['ok'])
        self.assertTrue(res.get('know_sleep'))
        self.assertEqual(res.get('know_sleep_kind'), 'remember')
        row = self.conn.execute(
            'SELECT screened, know_quiz_due FROM words WHERE id=?', (wid,)).fetchone()
        self.assertEqual(row['screened'], 1)
        self.assertIsNotNone(row['know_quiz_due'])
        nxt = service.next_card(self.conn)
        if nxt.get('card'):
            self.assertNotEqual(nxt['card'].get('word_id'), wid)
        self.assertIsNone(service.pick_know_quiz(self.conn))
        self._backdate_known(wid)
        quiz = service.pick_know_quiz(self.conn)
        self.assertIsNotNone(quiz)
        self.assertEqual(quiz['word_id'], wid)

    def test_easy_new_word_follows_screen_know(self):
        wid = self._first_head()
        res = service.do_review(self.conn, wid, 4)
        self.assertTrue(res.get('know_sleep'))
        self.assertEqual(res.get('know_sleep_kind'), 'easy')
        row = self.conn.execute(
            'SELECT screened, screen_at, know_quiz_due FROM words WHERE id=?',
            (wid,)).fetchone()
        self.assertEqual(row['screened'], 1)
        self.assertIsNotNone(row['screen_at'])
        due = datetime.fromisoformat(row['know_quiz_due'])
        if due.tzinfo is None:
            due = due.replace(tzinfo=timezone.utc)
        self.assertGreaterEqual((due - datetime.now(timezone.utc)).days, 6)
        self.assertIsNone(service.pick_know_quiz(self.conn))
        nxt = service.next_card(self.conn)
        if nxt.get('card'):
            self.assertNotEqual(nxt['card'].get('word_id'), wid)

    def test_fuzzy_new_word_still_returns_today(self):
        wid = self._first_head()
        res = service.do_review(self.conn, wid, 2)
        self.assertTrue(res['ok'])
        self.assertFalse(res.get('know_sleep'))
        row = self.conn.execute(
            'SELECT screened FROM words WHERE id=?', (wid,)).fetchone()
        self.assertNotEqual(row['screened'], 1)
        card = self.conn.execute(
            'SELECT due FROM cards WHERE word_id=?', (wid,)).fetchone()
        self.assertIsNotNone(card)
        due = datetime.fromisoformat(card['due'])
        if due.tzinfo is None:
            due = due.replace(tzinfo=timezone.utc)
        self.assertLess((due - datetime.now(timezone.utc)).total_seconds(), 15 * 60)

    def test_remember_quiz_wrong_returns_card_today(self):
        wid = self._first_head()
        service.do_review(self.conn, wid, 3)
        self._backdate_known(wid)
        quiz = service.pick_know_quiz(self.conn)
        gloss = self.conn.execute(
            'SELECT gloss FROM words WHERE id=?', (wid,)).fetchone()['gloss']
        wrong = next(g for g in quiz['options'] if g != gloss)
        service.submit_know_quiz(self.conn, wid, wrong)
        row = self.conn.execute(
            'SELECT screened FROM words WHERE id=?', (wid,)).fetchone()
        self.assertEqual(row['screened'], 3)
        card = self.conn.execute(
            'SELECT due FROM cards WHERE word_id=?', (wid,)).fetchone()
        self.assertIsNotNone(card)
        due = datetime.fromisoformat(card['due'])
        if due.tzinfo is None:
            due = due.replace(tzinfo=timezone.utc)
        self.assertLessEqual(due, datetime.now(timezone.utc) + timedelta(seconds=5))


if __name__ == '__main__':
    unittest.main()
