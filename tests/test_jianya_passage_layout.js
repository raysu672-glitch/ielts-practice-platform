/**
 * 阅读正文：段落字母单独成行，拆开的句子重新接成连续段落。
 */
const assert = require('assert')
const path = require('path')
const { pathToFileURL } = require('url')

async function main() {
  const mod = await import(
    pathToFileURL(
      path.join(__dirname, '..', 'sources', 'jianyazhenti', 'src', 'lib', 'passageLayout.ts'),
    ).href
  )
  const { buildPassageBlocks } = mod

  const oxytocin = buildPassageBlocks([
    { name: 'A', html: 'Oxytocin is a chemical, a hormone produced in the pituitary gland in the brain.' },
    { name: '', html: 'It was through various studies focusing on animals that scientists first became aware of the influence of oxytocin.' },
    { name: '', html: 'It is time, however, to revise this wholly optimistic view.' },
    { name: 'B', html: "Oxytocin's role in human behaviour first emerged in 2005." },
    { name: '', html: 'The study was the start of research into the effects of oxytocin on human interactions.' },
    { name: '', html: "'Now, everyone is interested.'" },
  ])
  assert.strictEqual(oxytocin.length, 2)
  assert.strictEqual(oxytocin[0].label, 'A')
  assert.strictEqual(oxytocin[0].paragraphs.length, 1)
  assert.match(oxytocin[0].paragraphs[0], /brain\. It was through various studies/)
  assert.match(oxytocin[0].paragraphs[0], /view\.$/)
  assert.strictEqual(oxytocin[1].label, 'B')
  assert.match(oxytocin[1].paragraphs[0], /2005\. The study was the start/)
  assert.match(oxytocin[1].paragraphs[0], /interested\.'$/)

  const bike = buildPassageBlocks([
    {
      name: 'A',
      html: 'The original idea for an urban bike-sharing scheme dates back to a summer’s day in Amsterdam in 1965. Provo wanted to change society.',
    },
    {
      name: '',
      html: 'In the centre of Amsterdam, they painted a small number of used bikes white.',
    },
    {
      name: 'B',
      html: 'Luud Schimmelpennink was heavily involved in the original scheme.',
    },
    { name: '', html: 'The police were opposed to Provo’s initiatives and removed them.' },
  ])
  assert.strictEqual(bike[0].paragraphs.length, 1)
  assert.match(bike[0].paragraphs[0], /1965\. Provo wanted to change society\. In the centre of Amsterdam/)
  assert.strictEqual(bike[1].paragraphs.length, 1)
  assert.match(bike[1].paragraphs[0], /scheme\. The police were opposed/)

  const headed = buildPassageBlocks([
    { name: '', html: 'THE CHALLENGE' },
    { name: 'A', html: 'Introduction' },
    { name: '', html: 'Although small-scale business training has become more common.' },
    { name: '', html: 'The purpose of this paper is to share lessons.' },
  ])
  assert.strictEqual(headed[0].label, '')
  assert.deepStrictEqual(headed[0].paragraphs, ['THE CHALLENGE'])
  assert.strictEqual(headed[1].label, 'A')
  assert.deepStrictEqual(headed[1].paragraphs[0], 'Introduction')
  assert.match(headed[1].paragraphs[1], /common\. The purpose of this paper/)

  const quote = buildPassageBlocks([
    { name: '', html: 'I am from a large, poor family.' },
    { name: '', html: "I have also bought myself decent clothes.'\n--Doreen Soko" },
    { name: 'A', html: 'Introduction' },
  ])
  assert.strictEqual(quote[0].paragraphs.length, 2)
  assert.match(quote[0].paragraphs[0], /family\.$/)
  assert.match(quote[0].paragraphs[1], /--Doreen Soko/)

  const quotedSentence = buildPassageBlocks([
    { name: 'C', html: 'According to Cheeseman, all these factors together make concrete hard to beat.' },
    { name: '', html: '‘Concrete is amazing stuff. ’' },
    { name: '', html: 'Making anything with similar properties is going to be very difficult.' },
  ])
  assert.strictEqual(quotedSentence[0].paragraphs.length, 1)
  assert.match(quotedSentence[0].paragraphs[0], /beat\. ‘Concrete is amazing stuff/)
  assert.match(quotedSentence[0].paragraphs[0], /difficult\.$/)

  const ellipsis = buildPassageBlocks([
    { name: 'D', html: 'Later this century, however, their more advanced successors may relate to their surroundings.' },
    { name: '', html: 'Moral questions then arise.…' },
    { name: '', html: 'Should we feel guilty about exploiting robots?' },
  ])
  assert.strictEqual(ellipsis[0].paragraphs.length, 1)
  assert.match(ellipsis[0].paragraphs[0], /surroundings\. Moral questions then arise/)
  assert.match(ellipsis[0].paragraphs[0], /robots\?$/)

  const deduped = buildPassageBlocks([
    { name: 'A', html: 'For more than forty years the cost of food has been rising.' },
    { name: '', html: 'It has now reached a point where a growing number of people believe that it is far too high.' },
    { name: 'B', html: 'The government needs to create sustainable farming and food sectors for the future.' },
    { name: '', html: 'For more than forty years the cost of food has been rising.' },
    { name: '', html: 'It has now reached a point where a growing number of people believe that it is far too high.' },
  ])
  assert.strictEqual(deduped.length, 2)
  assert.strictEqual(deduped[1].paragraphs.length, 1)
  assert.doesNotMatch(deduped[1].paragraphs[0], /forty years the cost of food/)

  const notes = buildPassageBlocks([
    { name: 'L', html: 'Finally, Richardson pointed out that the divide is not so clear cut.' },
    { name: '', html: '* terraforming: modifying a planet’s atmosphere to suit human needs' },
    { name: '', html: '** singularity: the point when robots will be able to start creating ever more sophisticated versions of themselves' },
  ])
  assert.strictEqual(notes[0].paragraphs.length, 3)
  assert.match(notes[0].paragraphs[0], /clear cut\.$/)
  assert.match(notes[0].paragraphs[1], /^\* terraforming/)
  assert.match(notes[0].paragraphs[2], /^\*\* singularity/)

  const glossaries = buildPassageBlocks([
    { name: 'E', html: 'He himself started carving a variety of subjects in stone, including masks.' },
    { name: '', html: 'Mayan: belonging to an ancient civilisation that inhabited parts of current-day Mexico.' },
    { name: 'F', html: 'Although the senses of taste and smell appear to have deteriorated.' },
    { name: '', html: '1. Echolocation: the perception of objects by means of sound wave echoes.' },
    { name: 'J', html: 'The 17th century was thus a formative period in the establishment of scientific English.' },
    { name: '', html: '1 lingua franca: a language which is used for communication between groups of people who speak different languages.' },
    { name: 'E', html: 'Any one with the right skills could go to their lab and do this.’' },
    { name: '', html: '\u200b* mutations: changes in an organism’s genetic structure that can be passed down to later generations' },
  ])
  assert.strictEqual(glossaries[0].paragraphs.length, 2)
  assert.match(glossaries[0].paragraphs[0], /masks\.$/)
  assert.match(glossaries[0].paragraphs[1], /^Mayan:/)
  assert.strictEqual(glossaries[1].paragraphs.length, 2)
  assert.match(glossaries[1].paragraphs[1], /^1\. Echolocation:/)
  assert.strictEqual(glossaries[2].paragraphs.length, 2)
  assert.match(glossaries[2].paragraphs[1], /^1 lingua franca:/)
  assert.strictEqual(glossaries[3].paragraphs.length, 2)
  assert.match(glossaries[3].paragraphs[1], /\* mutations:/)

  const table = buildPassageBlocks([
    { name: 'C', html: 'As shown in Table 1 the unpredictable noise produced more errors.' },
    { name: '', html: '__________Unpredictable Noise___Predictable Noise___Average' },
    { name: '', html: 'Lound noise________40.1_____________31.8__________35.9__' },
    { name: '', html: 'Table 1: Proofreading Errors and Noise' },
  ])
  assert.strictEqual(table[0].paragraphs.length, 3)
  assert.match(table[0].paragraphs[0], /more errors\.$/)
  assert.match(table[0].paragraphs[1], /Unpredictable Noise/)
  assert.match(table[0].paragraphs[1], /Lound noise/)
  assert.doesNotMatch(table[0].paragraphs[0], /Unpredictable Noise___/)
  assert.strictEqual(table[0].paragraphs[2], 'Table 1: Proofreading Errors and Noise')

  const dupNote = buildPassageBlocks([
    { name: 'I', html: 'In America the period of huge productivity gains in transportation may be almost over.' },
    { name: '', html: "* hold: ship's storage area below deck." },
    { name: '', html: "* hold: ship's storage area below deck" },
  ])
  assert.strictEqual(dupNote[0].paragraphs.length, 2)
  assert.match(dupNote[0].paragraphs[1], /^\* hold:/)

  const colonSentence = buildPassageBlocks([
    { name: 'A', html: 'Bats have a problem: how to find their way around in the dark.' },
    { name: '', html: 'They use echolocation to navigate.' },
  ])
  assert.strictEqual(colonSentence[0].paragraphs.length, 1)
  assert.match(colonSentence[0].paragraphs[0], /dark\. They use echolocation/)

  const blankSentence = buildPassageBlocks([
    { name: 'F', html: 'Linguists also make great use of structured sessions.' },
    {
      name: '',
      html: 'There are also several direct methods of elicitation, such as asking informants to fill in the blanks in a substitution frame (e.g I ___ see a car).',
    },
  ])
  assert.strictEqual(blankSentence[0].paragraphs.length, 1)
  assert.match(blankSentence[0].paragraphs[0], /sessions\. There are also several direct methods/)
  assert.match(blankSentence[0].paragraphs[0], /I ___ see a car/)

  console.log('test_jianya_passage_layout.js ok')
}

main().catch((err) => {
  console.error(err)
  process.exit(1)
})
