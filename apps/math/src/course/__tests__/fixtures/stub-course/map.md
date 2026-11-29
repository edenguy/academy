# Stub course map

## ג. Lessons

### נושא 1: Alpha

| # | id | title | hours | requires |
|---|----|-------|-------|----------|
| 01 | `999-01-first` | פתיחה | 1 | ידע קודם |
| 02 | `999-02-second` | המשך | 1 | 01 |
| 03 | `999-03-extra` | העשרה | 1 | 02 |

### נושא 2: Beta

| # | id | title | hours | requires |
|---|----|-------|-------|----------|
| 04 | `999-04-fourth` | ארבע | 2 | 02 |
| 05 | `999-05-last` | סיום | 2 | 04, 03 |

## ד. Graph

```mermaid
graph TD
  L01 --> L02
  L02 --> L03
  L02 --> L04
  L04 --> L05
  L03 --> L05
  classDef optional stroke-dasharray: 4;
  class L03 optional;
```

### 1. Alpha (3 שעות)

### 2. Beta (4 שעות)
