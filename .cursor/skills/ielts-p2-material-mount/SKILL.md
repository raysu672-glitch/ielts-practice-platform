---
name: ielts-p2-material-mount
description: >-
  雅思口语 Part 2：先定方向，小问按分步示范，事实说完再挂精神层面补充（约30秒）。
  当要写/改 P2 题目素材、答题线、示范或套题页时使用。
  文件：p2-anchors-data.js、p2-data.js、scripts/p2_demo_bank.py、scripts/p2_spirit_bank.py、scripts/rebuild_p2_p1_system.py、p2-app.js。
---

# 雅思口语 Part 2（方向 → 小问分步 → 精神层面补充）

## 总纲（现行）

**背素材 = 精神层面补充（约 8 类 + 可选收获），不是旧短核，也不是 8 个生活锚点包。**

套题答题：

1. **先锁具体方向**（方向组 A–J；可复用，对不上不硬挂）  
2. **开头 hook** + **每小问分步**（正面 + 展开；中途小问不说感受；频次类只回一句）  
3. **事实说完若还差约 30 秒**，再挂本题标明的**精神层面补充**（中文四步记忆，开口说英文标准段）  
4. **可选收获**只在对得上时短补一句；本题写「无」的不要硬挂

真源文档（解析入库）：`G:\口语\雅思P2-精神层面补充.md`、`G:\口语\雅思P2-小问分步示范.md`

## 硬约束

- 精神段不要用来顶替「怎么解决」等事实过程。  
- he/she 按本题方向换成实际性别。  
- 背素材页只展示精神库，**不挂 63 题 cuePoints**。  
- 当季题量对齐雅思哥 `oral_season`（2026.9–12 = 63：新题 36 + 保留 27）。  
- 不拆男生版/女生版。

## 改/写流程

1. 改 md 后跑 `python scripts/parse_p2_demo_mds.py` → 更新 `p2_demo_bank.py` / `p2_spirit_bank.py`。  
2. 跑 `python scripts/rebuild_p2_p1_system.py`。  
3. 跑 `python scripts/audit_p2_p1_anchor.py`（HIGH 须为 0）。  
4. 本地抽查：背素材=精神类；套题=方向+小问分步+精神段+可选收获。

## 仓库入口

`scripts/parse_p2_demo_mds.py` · `scripts/p2_demo_bank.py` · `scripts/p2_spirit_bank.py` · `scripts/rebuild_p2_p1_system.py` · `scripts/audit_p2_p1_anchor.py` · `sources/kouyulianxi/p2-anchors-data.js` · `sources/kouyulianxi/p2-data.js` · `sources/kouyulianxi/p2-app.js`
