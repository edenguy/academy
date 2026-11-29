# שיעור 03: תלות לינארית ויחידות ההצגה

| | |
|---|---|
| **מספר השיעור** | 03 (`03-linear-dependence`) |
| **נושא** | וקטורים, פרק "תלות לינארית ויחידות ההצגה" |
| **סעיפי התוכנית** | סעיפים 5, 8, 9 ו-10 בפרק הווקטורים: עמ' 4 בתוכנית. במפת הקורס: 1.2.2, 1.2.5, 1.2.6, 1.2.7 |
| **ידע מקדים** | שיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)), שיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)) |
| **זמן משוער** | כ-110 דקות: כ-45 דקות קריאה ודוגמאות, כ-65 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

סעיף 10 בתוכנית (1.2.7 במפה) מתחלק בין שני שיעורים: כאן מציגים את עקרון יחידות ההצגה ואת השוואת המקדמים, ושיעור 04 (`04-vector-ratios-proofs`) מיישם אותם ליחסי קטעים ולהוכחת משפטים.

---

## מטרות

בסוף השיעור תדעו:

1. להגדיר מתי וקטור תלוי לינארית בקבוצת וקטורים, ומתי קבוצה היא תלויה או בלתי תלויה לינארית.
2. לקבוע אם קבוצה נתונה של שניים, שלושה או ארבעה וקטורים תלויה, ולנמק.
3. להסביר למה שלושה וקטורים בלתי תלויים פורשים את המרחב, ולמה שלושה וקטורים במישור וארבעה במרחב תמיד תלויים.
4. לנסח את יחידות ההצגה ולהוכיח אותה.
5. להשוות מקדמים כדי למצוא פרמטר, וכדי לקבוע שנקודה **אינה** על ישר או **אינה** במישור.

---

## ידע מקדים

משיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)):

- **צירוף לינארי** של $\underline{u_1},\dots,\underline{u_n}$: וקטור מהצורה $t_1\underline{u_1}+\dots+t_n\underline{u_n}$.
- **משפט הישר:** וקטור שאינו אפס הוא מהצורה $a\cdot\overrightarrow{AB}$ אם ורק אם הוא מקביל לישר $AB$.
- **משפט המישור:** אם $A$, $B$, $C$ אינן על ישר אחד, וקטור הוא צירוף לינארי של $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ אם ורק אם הוא מקביל למישור $ABC$ (כלומר נמצא בו או במישור מקביל לו).
- **המבחנים:** $R$ על הישר $PQ$ אם ורק אם $\overrightarrow{PR}=t\cdot\overrightarrow{PQ}$; $P$ במישור $ABC$ אם ורק אם $\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$.

משיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)): חוקי החיבור והכפל בסקלר, וההבעה של וקטורים בתיבה ובפירמידה לפי מסלול.

---

## הסבר מלא

### 1. וקטור שתלוי באחרים

בשיעור 02 שאלנו "אילו וקטורים אפשר לבנות מווקטורים נתונים". עכשיו נותנים לזה שם.

**הגדרה.** וקטור $\underline{p}$ **תלוי לינארית** בווקטורים $\underline{u_1},\dots,\underline{u_n}$ אם אפשר להביע אותו כצירוף לינארי שלהם:

$$\underline{p}=t_1\underline{u_1}+\dots+t_n\underline{u_n}.$$

**הגדרה.** קבוצה של וקטורים היא **בלתי תלויה לינארית** אם **אף** וקטור בה אינו צירוף לינארי של הווקטורים האחרים בה. אם יש בה וקטור שהוא צירוף לינארי של האחרים, הקבוצה **תלויה לינארית**.

המשמעות: בקבוצה תלויה יש וקטור "מיותר", שאפשר לבנות אותו מהאחרים. בקבוצה בלתי תלויה כל וקטור מוסיף כיוון חדש.

דוגמאות:

- $\{\underline{u},\ \underline{v},\ \underline{u}+\underline{v}\}$ תלויה: הווקטור השלישי הוא סכום שני הראשונים.
- $\{2\underline{u}-4\underline{v},\ -3\underline{u}+6\underline{v}\}$ תלויה: $-3\underline{u}+6\underline{v}=-\frac{3}{2}(2\underline{u}-4\underline{v})$.
- כל קבוצה של שני וקטורים או יותר שיש בה וקטור האפס תלויה: $\underline{0}=0\cdot\underline{u}+0\cdot\underline{v}+\dots$, כלומר וקטור האפס הוא צירוף לינארי של האחרים.

שימו לב: מספיק ש**אחד** הווקטורים יהיה צירוף של האחרים כדי שהקבוצה תהיה תלויה. לא כל וקטור בקבוצה תלויה חייב להיות כזה. למשל ב-$\{\underline{u},\ 2\underline{u},\ \underline{v}\}$ (כאשר $\underline{v}$ אינו מקביל ל-$\underline{u}$) הווקטור $2\underline{u}$ הוא צירוף של האחרים, אבל $\underline{v}$ אינו.

### 2. מבחן האפס

יש דרך נוחה לבדוק אי-תלות, והיא גם הבסיס ליחידות ההצגה.

**מבחן האפס.** הקבוצה $\{\underline{u_1},\dots,\underline{u_n}\}$ בלתי תלויה לינארית אם ורק אם הדרך היחידה לקבל מהם את וקטור האפס היא עם כל המקדמים $0$. כלומר:

$$t_1\underline{u_1}+\dots+t_n\underline{u_n}=\underline{0}\quad\Longrightarrow\quad t_1=\dots=t_n=0.$$

**הוכחה.** נוכיח שהקבוצה **תלויה** אם ורק אם יש צירוף ששווה ל-$\underline{0}$ ולא כל מקדמיו $0$.

- נניח שיש צירוף כזה, ולמשל $t_1\neq 0$. מעבירים אגפים ומחלקים ב-$t_1$:
  $$\underline{u_1}=-\frac{t_2}{t_1}\underline{u_2}-\dots-\frac{t_n}{t_1}\underline{u_n}.$$
  כלומר $\underline{u_1}$ הוא צירוף לינארי של האחרים, והקבוצה תלויה.
- להפך, נניח שהקבוצה תלויה, ולמשל $\underline{u_1}=c_2\underline{u_2}+\dots+c_n\underline{u_n}$. אז
  $$1\cdot\underline{u_1}-c_2\underline{u_2}-\dots-c_n\underline{u_n}=\underline{0},$$
  וזה צירוף ששווה ל-$\underline{0}$ עם מקדם $1$, שאינו $0$.

### 3. שני וקטורים, שלושה וקטורים: התמונה הגאומטרית

**שני וקטורים.** הקבוצה $\{\underline{u},\underline{v}\}$ תלויה אם ורק אם אחד מהם כפולה של השני. לפי משפט הישר, לשני וקטורים שאינם אפס פירוש הדבר שהם **מקבילים** (נמצאים על ישר אחד או על ישרים מקבילים). לכן:

> שני וקטורים בלתי תלויים $\Longleftrightarrow$ שניהם אינם אפס, והם אינם מקבילים.

בפרט, אם $A$, $B$, $C$ אינן על ישר אחד, $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ בלתי תלויים.

**שלושה וקטורים.** מציירים את שלושתם מאותה נקודה: $\overrightarrow{AB}$, $\overrightarrow{AC}$, $\overrightarrow{AD}$.

> שלושה וקטורים בלתי תלויים $\Longleftrightarrow$ הנקודות $A$, $B$, $C$, $D$ אינן במישור אחד.

הסבר:

- נניח ש-$A$, $B$, $C$, $D$ אינן במישור אחד. אילו היה $\overrightarrow{AD}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$, הנקודה $D$ הייתה במישור $ABC$ לפי משפט המישור (שימו לב: $A$, $B$, $C$ אינן על ישר אחד, כי אחרת היה מישור שמכיל את הישר הזה ואת $D$). זו סתירה. באותו אופן $\overrightarrow{AB}$ אינו צירוף של $\overrightarrow{AC}$, $\overrightarrow{AD}$ (אחרת $B$ במישור $ACD$), ו-$\overrightarrow{AC}$ אינו צירוף של $\overrightarrow{AB}$, $\overrightarrow{AD}$. לכן הקבוצה בלתי תלויה.
- נניח שארבע הנקודות במישור אחד. אם $A$, $B$, $C$ אינן על ישר אחד, אז $\overrightarrow{AD}$ נמצא במישור $ABC$ ולפי משפט המישור הוא צירוף של $\overrightarrow{AB}$, $\overrightarrow{AC}$. אם $A$, $B$, $C$ על ישר אחד, אז אחד מהווקטורים $\overrightarrow{AB}$, $\overrightarrow{AC}$ הוא כפולה של השני. בשני המקרים הקבוצה תלויה.

**מה זה נותן בתרגילים.** שלושה מקצועות שיוצאים מקודקוד אחד של תיבה, או של פירמידה משולשת, הם שלושה וקטורים בלתי תלויים: ארבעת הקצוות שלהם אינם במישור אחד. לכן כשבשאלה מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$ בתיבה, הקבוצה $\{\underline{u},\underline{v},\underline{w}\}$ בלתי תלויה. כדאי לכתוב את המשפט הזה במפורש בפתרון, לפני שמשווים מקדמים.

### 4. שלושה וקטורים בלתי תלויים פורשים את המרחב

**משפט הפרישה.** יהיו $A$, $B$, $C$, $D$ ארבע נקודות שאינן במישור אחד. אז **כל** וקטור במרחב הוא צירוף לינארי של $\overrightarrow{AB}$, $\overrightarrow{AC}$, $\overrightarrow{AD}$.

אומרים ששלושת הווקטורים **פורשים** את המרחב התלת-ממדי.

**הסבר.** יהי וקטור כלשהו. מציירים אותו מהנקודה $A$, וראשו הוא נקודה $P$. מעבירים דרך $P$ ישר מקביל ל-$AD$. הישר $AD$ חותך את המישור $ABC$ (בנקודה $A$) ואינו מוכל בו, ולכן גם הישר המקביל לו חותך את המישור $ABC$, בנקודה שנסמן $Q$. עכשיו

$$\overrightarrow{AP}=\overrightarrow{AQ}+\overrightarrow{QP}.$$

- $\overrightarrow{AQ}$ נמצא במישור $ABC$, ולפי משפט המישור $\overrightarrow{AQ}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$.
- $\overrightarrow{QP}$ נמצא על ישר מקביל ל-$AD$, ולפי משפט הישר $\overrightarrow{QP}=r\cdot\overrightarrow{AD}$ (אם $P=Q$ לוקחים $r=0$).

ולכן $\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}+r\cdot\overrightarrow{AD}$.

זו אותה בנייה כמו במשפט המישור, עם ממד אחד נוסף: שם ירדנו מ-$P$ אל הישר $AB$ במקביל ל-$AC$, וכאן יורדים מ-$P$ אל המישור $ABC$ במקביל ל-$AD$.

הסדר שכדאי לזכור:

| כמה וקטורים בלתי תלויים | מה הם פורשים | מאיזה שיעור |
|---|---|---|
| אחד (שאינו אפס) | את כל הווקטורים המקבילים לישר | שיעור 02, משפט הישר |
| שניים | את כל הווקטורים המקבילים למישור | שיעור 02, משפט המישור |
| שלושה | את כל הווקטורים במרחב | משפט הפרישה |

### 5. שלושה במישור, ארבעה במרחב: תמיד תלויים

**משפט.**

1. כל שלושה וקטורים שנמצאים במישור אחד (או מקבילים לו) הם קבוצה תלויה לינארית.
2. כל ארבעה וקטורים במרחב הם קבוצה תלויה לינארית.

**הסבר.**

1. יהיו $\underline{a}$, $\underline{b}$, $\underline{c}$ שלושה וקטורים מקבילים למישור אחד. אם $\underline{a}$ ו-$\underline{b}$ תלויים, אחד מהם כפולה של השני, והוא צירוף של שני האחרים (עם מקדם $0$ ל-$\underline{c}$). אם $\underline{a}$ ו-$\underline{b}$ בלתי תלויים, מציירים אותם מנקודה אחת כ-$\overrightarrow{AB}$, $\overrightarrow{AC}$. הנקודות $A$, $B$, $C$ אינן על ישר אחד, ולפי משפט המישור $\underline{c}$ הוא צירוף לינארי שלהם. בשני המקרים הקבוצה תלויה.
2. יהיו $\underline{a}$, $\underline{b}$, $\underline{c}$, $\underline{d}$ ארבעה וקטורים. אם $\underline{a}$, $\underline{b}$, $\underline{c}$ תלויים, אחד מהם הוא צירוף של שני האחרים, ולכן גם של שלושת האחרים (עם מקדם $0$ ל-$\underline{d}$). אם הם בלתי תלויים, מציירים אותם מנקודה אחת כ-$\overrightarrow{AB}$, $\overrightarrow{AC}$, $\overrightarrow{AD}$. לפי סעיף 3 ארבע הנקודות אינן במישור אחד, ולפי משפט הפרישה $\underline{d}$ הוא צירוף לינארי שלהם. בשני המקרים הקבוצה תלויה.

למשל: אם $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים, הקבוצה $\{\underline{u},\ \underline{v},\ \underline{w},\ \underline{u}+2\underline{v}+3\underline{w}\}$ תלויה. ובמישור: $\{\underline{u}+\underline{v},\ \underline{u}-\underline{v},\ 3\underline{u}+\underline{v}\}$ תלויה, כי $3\underline{u}+\underline{v}=2(\underline{u}+\underline{v})+1\cdot(\underline{u}-\underline{v})$.

המסקנה: במישור יש לכל היותר שני וקטורים בלתי תלויים, ובמרחב לכל היותר שלושה.

### 6. יחידות ההצגה

משפט הפרישה אומר שכל וקטור **אפשר** לכתוב בעזרת שלושה וקטורים בלתי תלויים. עכשיו נראה שאפשר לעשות זאת רק **בדרך אחת**.

**משפט יחידות ההצגה.** תהי $\{\underline{u_1},\dots,\underline{u_n}\}$ קבוצה בלתי תלויה לינארית. אם

$$s_1\underline{u_1}+\dots+s_n\underline{u_n}=t_1\underline{u_1}+\dots+t_n\underline{u_n},$$

אז $s_1=t_1$, $s_2=t_2$, ..., $s_n=t_n$.

**הוכחה.** מעבירים הכול לאגף אחד ומכנסים:

$$(s_1-t_1)\underline{u_1}+\dots+(s_n-t_n)\underline{u_n}=\underline{0}.$$

הקבוצה בלתי תלויה, ולכן לפי מבחן האפס כל המקדמים הם $0$: $s_1-t_1=0$, ..., $s_n-t_n=0$.

בשני המקרים שהתוכנית מדגישה:

- **במישור:** אם $\underline{u}$, $\underline{v}$ בלתי תלויים, לכל וקטור במישור שלהם יש הצגה **אחת ויחידה** $s\underline{u}+t\underline{v}$. (קיום: משפט המישור. יחידות: המשפט שלמעלה.)
- **במרחב:** אם $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים, לכל וקטור במרחב יש הצגה **אחת ויחידה** $s\underline{u}+t\underline{v}+r\underline{w}$. (קיום: משפט הפרישה.)

**בלי אי-תלות אין יחידות.** אם $\underline{v}=2\underline{u}$, אז $\underline{u}+\underline{v}=3\underline{u}+0\cdot\underline{v}=-\underline{u}+2\underline{v}$: שלוש הצגות שונות של אותו וקטור. לכן לפני שמשווים מקדמים חייבים לוודא שהקבוצה בלתי תלויה.

### 7. השוואת מקדמים

יחידות ההצגה הופכת משוואה אחת בין וקטורים לכמה משוואות בין מספרים:

> אם $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים ו-$s\underline{u}+t\underline{v}+r\underline{w}=s'\underline{u}+t'\underline{v}+r'\underline{w}$, אז $s=s'$, $t=t'$, $r=r'$.

זו **השוואת מקדמים**. היא הכלי למציאת פרמטרים, והיא גם הדרך להראות שמשהו **לא** מתקיים. השיטה:

1. **מביעים** את שני האגפים בעזרת אותם וקטורים בלתי תלויים, ומסדרים: מקדם אחד לכל וקטור.
2. **מציינים** שהווקטורים בלתי תלויים, ולמה.
3. **משווים** מקדם מול מקדם ומקבלים מערכת משוואות.
4. **פותרים.** אם יש יותר משוואות מנעלמים, פותרים מחלק מהן ו**בודקים** בשאר. אם הבדיקה נכשלת, אין פתרון.

שלושה מצבים נפוצים:

- **וקטור מקביל לישר / נקודה על ישר:** דורשים $\overrightarrow{PR}=\lambda\cdot\overrightarrow{PQ}$ ומשווים מקדמים.
- **נקודה במישור:** דורשים $\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$ ומשווים מקדמים. במרחב מתקבלות שלוש משוואות בשני נעלמים $s$, $t$ (ועוד הפרמטר, אם יש).
- **וקטור מקביל למישור:** אם $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים ו-$\underline{u}$, $\underline{v}$ נמצאים במישור, וקטור $s\underline{u}+t\underline{v}+r\underline{w}$ מקביל למישור אם ורק אם $r=0$. נימוק: וקטור מקביל למישור הוא צירוף של $\underline{u}$, $\underline{v}$ בלבד (משפט המישור), כלומר הצגה עם מקדם $0$ ל-$\underline{w}$, ולפי היחידות זו ההצגה היחידה שלו.

בשיעור 04 נשתמש באותה שיטה כדי למצוא יחסי קטעים ולהוכיח משפטים גאומטריים.

---

## דוגמאות פתורות

### דוגמה 1 [מקורית]: תלויה או בלתי תלויה?

בתיבה $ABCDA'B'C'D'$ (הבסיס התחתון $ABCD$, והקודקוד $A'$ מעל $A$ וכן הלאה) מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. קבעו לכל קבוצה אם היא תלויה לינארית.

א. $\{\overrightarrow{AB},\ \overrightarrow{AD}\}$
ב. $\{\overrightarrow{AB},\ \overrightarrow{AD},\ \overrightarrow{AC}\}$
ג. $\{\overrightarrow{AB},\ \overrightarrow{AD},\ \overrightarrow{AA'}\}$
ד. $\{\overrightarrow{AB},\ \overrightarrow{AD},\ \overrightarrow{AA'},\ \overrightarrow{AC'}\}$
ה. $\{\overrightarrow{AB},\ \overrightarrow{C'D'}\}$

**פתרון.**

א. בלתי תלויה: $A$, $B$, $D$ אינן על ישר אחד, ולכן שני הווקטורים אינם אפס ואינם מקבילים.
ב. תלויה: $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$. (וגם בלי לחשב: אלה שלושה וקטורים במישור אחד.)
ג. בלתי תלויה: $A$, $B$, $D$, $A'$ אינן במישור אחד.
ד. תלויה: $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$. (וגם בלי לחשב: ארבעה וקטורים במרחב.)
ה. תלויה: $\overrightarrow{C'D'}=-\overrightarrow{AB}=-\underline{u}$, כפולה של $\overrightarrow{AB}$.

### דוגמה 2 [מקורית]: למצוא את הצירוף

$\underline{u}$ ו-$\underline{v}$ בלתי תלויים. נתון $\underline{p}=2\underline{u}-\underline{v}$, $\underline{q}=\underline{u}+3\underline{v}$, $\underline{r}=4\underline{u}-9\underline{v}$. הראו שהקבוצה $\{\underline{p},\underline{q},\underline{r}\}$ תלויה, והביעו את $\underline{r}$ כצירוף לינארי של $\underline{p}$ ו-$\underline{q}$.

**פתרון.** שלושת הווקטורים הם צירופים של $\underline{u}$, $\underline{v}$, ולכן הם במישור אחד. שלושה וקטורים במישור תמיד תלויים (סעיף 5). כדי למצוא את הצירוף מחפשים $s$, $t$ כך ש-$\underline{r}=s\underline{p}+t\underline{q}$:

$$4\underline{u}-9\underline{v}=s(2\underline{u}-\underline{v})+t(\underline{u}+3\underline{v})=(2s+t)\underline{u}+(-s+3t)\underline{v}.$$

$\underline{u}$, $\underline{v}$ בלתי תלויים, ולכן משווים מקדמים:

$$2s+t=4,\qquad -s+3t=-9.$$

מהמשוואה הראשונה $t=4-2s$. מציבים בשנייה: $-s+12-6s=-9$, כלומר $7s=21$, $s=3$, ואז $t=-2$.

$$\underline{r}=3\underline{p}-2\underline{q}.$$

בדיקה: $3(2\underline{u}-\underline{v})-2(\underline{u}+3\underline{v})=6\underline{u}-3\underline{v}-2\underline{u}-6\underline{v}=4\underline{u}-9\underline{v}$. נכון.

### דוגמה 3 [מקורית]: השוואת מקדמים

$\underline{u}$ ו-$\underline{v}$ בלתי תלויים. מצאו את $x$ ואת $y$ אם נתון

$$(x-1)\underline{u}+2y\,\underline{v}=3\underline{u}+(x+y)\underline{v}.$$

**פתרון.** שני האגפים הם הצגות של אותו וקטור בעזרת $\underline{u}$, $\underline{v}$ הבלתי תלויים. לפי יחידות ההצגה המקדמים שווים:

$$x-1=3,\qquad 2y=x+y.$$

מהראשונה $x=4$. מהשנייה $y=x=4$.

### דוגמה 4 [בגרות]: פרמטרים ונקודה במישור

**מקור:** קיץ תשפ"ו (2026), מועד א', שאלון 035572, שאלה 2, סעיף ג.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2026/6/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. סעיפים א–ב של השאלה נפתרו בשיעור 02 (דוגמה 5), ותשובותיהם מובאות כאן. סעיפים ד–ה שייכים לשיעורים מאוחרים יותר.

נתונה תיבה $ABCDA'B'C'D'$ (בסרטוט: הבסיס התחתון $ABCD$, והקודקודים $A'$, $B'$, $C'$, $D'$ מעל $A$, $B$, $C$, $D$ בהתאמה).
נסמן: $\overrightarrow{AD}=\underline{u}$, $\overrightarrow{AB}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$.
הנקודה $E$ היא אמצע המקצוע $BB'$.
הנקודה $M$ מקיימת $\overrightarrow{BM}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}+\frac{1}{12}\underline{w}$.

*(תשובות סעיפים א–ב, משיעור 02: $\overrightarrow{EA}=-\underline{v}-\frac{1}{2}\underline{w}$, $\overrightarrow{EC}=\underline{u}-\frac{1}{2}\underline{w}$, $\overrightarrow{EM}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}-\frac{5}{12}\underline{w}$.)*

נתון: $\overrightarrow{EM}=a\cdot\overrightarrow{EA}+b\cdot\overrightarrow{EC}$. $a$ ו-$b$ הם פרמטרים.

ג. (1) מצאו את הערך של $a$ ואת הערך של $b$.
(2) האם הנקודה $M$ נמצאת במישור $AEC$? נמקו את תשובתכם.

**פתרון.**

**(1)** מביעים את אגף ימין בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$:

$$a\cdot\overrightarrow{EA}+b\cdot\overrightarrow{EC}=a\left(-\underline{v}-\frac{1}{2}\underline{w}\right)+b\left(\underline{u}-\frac{1}{2}\underline{w}\right)=b\,\underline{u}-a\,\underline{v}-\frac{a+b}{2}\underline{w}.$$

לפי הנתון זה שווה ל-$\overrightarrow{EM}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}-\frac{5}{12}\underline{w}$.

$\underline{u}$, $\underline{v}$, $\underline{w}$ הם שלושה מקצועות של התיבה שיוצאים מהקודקוד $A$. הם אינם במישור אחד, ולכן הם בלתי תלויים לינארית. לפי יחידות ההצגה משווים מקדמים:

$$b=\frac{1}{6},\qquad -a=-\frac{2}{3},\qquad -\frac{a+b}{2}=-\frac{5}{12}.$$

משתי הראשונות: $a=\frac{2}{3}$, $b=\frac{1}{6}$. בודקים בשלישית: $-\frac{1}{2}\left(\frac{2}{3}+\frac{1}{6}\right)=-\frac{1}{2}\cdot\frac{5}{6}=-\frac{5}{12}$. מתקיים.

$$a=\frac{2}{3},\qquad b=\frac{1}{6}.$$

**(2)** כן. הנקודות $A$, $E$, $C$ אינן על ישר אחד ($\overrightarrow{EA}$ ו-$\overrightarrow{EC}$ אינם כפולה זה של זה: ב-$\overrightarrow{EC}$ יש $\underline{u}$ ואין $\underline{v}$, וב-$\overrightarrow{EA}$ להפך). הווקטור $\overrightarrow{EM}=\frac{2}{3}\overrightarrow{EA}+\frac{1}{6}\overrightarrow{EC}$ הוא צירוף לינארי של $\overrightarrow{EA}$ ו-$\overrightarrow{EC}$, והוא יוצא מהנקודה $E$ שבמישור. לפי מבחן הנקודה במישור (שיעור 02), $M$ נמצאת במישור $AEC$.

הערה: שלוש משוואות ושני נעלמים. המשוואה השלישית היא הבדיקה: אילו לא התקיימה, לא היו $a$, $b$ מתאימים, ו-$M$ לא הייתה במישור. ראו דוגמה 6.

### דוגמה 5 [מקורית]: פרמטר מתנאי הקבלה

$ABCD$ מקבילית, $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הנקודה $F$ היא אמצע הצלע $CD$, והנקודה $E$ על הצלע $BC$ מקיימת $\overrightarrow{BE}=t\cdot\overrightarrow{BC}$. מצאו את $t$ שעבורו $EF\parallel BD$.

**פתרון.**

- $\overrightarrow{BC}=\underline{v}$, ולכן $\overrightarrow{EC}=(1-t)\underline{v}$.
- $\overrightarrow{CF}=\frac{1}{2}\overrightarrow{CD}=-\frac{1}{2}\underline{u}$.
- $\overrightarrow{EF}=\overrightarrow{EC}+\overrightarrow{CF}=-\frac{1}{2}\underline{u}+(1-t)\underline{v}$.
- $\overrightarrow{BD}=\underline{v}-\underline{u}$.

$EF\parallel BD$ פירושו שקיים $\lambda$ כך ש-$\overrightarrow{EF}=\lambda\cdot\overrightarrow{BD}$:

$$-\frac{1}{2}\underline{u}+(1-t)\underline{v}=-\lambda\underline{u}+\lambda\underline{v}.$$

$\underline{u}$, $\underline{v}$ בלתי תלויים (צלעות סמוכות של מקבילית), ולכן:

$$-\frac{1}{2}=-\lambda,\qquad 1-t=\lambda.$$

מכאן $\lambda=\frac{1}{2}$ ו-$t=\frac{1}{2}$.

הגיוני: עבור $t=\frac{1}{2}$ הנקודה $E$ היא אמצע $BC$, ו-$EF$ הוא קטע אמצעים במשולש $BCD$, שמקביל ל-$BD$ ושווה לחציו. זה מתאים ל-$\lambda=\frac{1}{2}$.

### דוגמה 6 [מקורית]: נקודה שאינה במישור

בתיבה $ABCDA'B'C'D'$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. האם הקודקוד $C'$ נמצא במישור $AB'D'$?

**פתרון.** $C'$ במישור $AB'D'$ אם ורק אם קיימים $s$, $t$ כך ש-$\overrightarrow{AC'}=s\cdot\overrightarrow{AB'}+t\cdot\overrightarrow{AD'}$.

- $\overrightarrow{AB'}=\underline{u}+\underline{w}$, $\overrightarrow{AD'}=\underline{v}+\underline{w}$, $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$.
- $s(\underline{u}+\underline{w})+t(\underline{v}+\underline{w})=s\underline{u}+t\underline{v}+(s+t)\underline{w}$.

$\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים (מקצועות מקודקוד אחד של תיבה). משווים מקדמים:

$$s=1,\qquad t=1,\qquad s+t=1.$$

משתי הראשונות $s+t=2$, וזה סותר את השלישית. אין $s$, $t$ מתאימים, ולכן $C'$ **אינה** במישור $AB'D'$.

השוו לדוגמה 4 בשיעור 02: שם מצאנו מקדמים והראינו ש-$C'$ **כן** במישור $AEF$. כדי לומר "לא" צריך את יחידות ההצגה: בלעדיה, אי אפשר לדעת שאין דרך אחרת לכתוב את $\overrightarrow{AC'}$.

---

## תרגול מדורג

בכל התרגילים, "בלתי תלויים" פירושו בלתי תלויים לינארית.

### רמה א: בסיסי

**א1 [מקורית].** $\underline{u}$, $\underline{v}$, $\underline{w}$ הם שלושה מקצועות שיוצאים מקודקוד אחד של תיבה. קבעו לכל קבוצה אם היא תלויה או בלתי תלויה, ונמקו בקצרה.

1. $\{\underline{u},\ 3\underline{u}\}$
2. $\{\underline{u},\ \underline{v},\ \underline{u}-\underline{v}\}$
3. $\{\underline{u},\ \underline{v},\ \underline{w}\}$
4. $\{\underline{u},\ \underline{v},\ \underline{w},\ \underline{u}+\underline{v}+\underline{w}\}$
5. $\{\underline{u}+\underline{v},\ \underline{w}\}$
6. $\{\underline{u},\ \underline{v},\ \underline{0}\}$

**א2 [מקורית].** $\underline{u}$ ו-$\underline{v}$ בלתי תלויים. מצאו את $x$ ואת $y$ בכל מקרה.

1. $x\underline{u}+3\underline{v}=2\underline{u}+(y-1)\underline{v}$
2. $(x+y)\underline{u}+(x-y)\underline{v}=5\underline{u}+\underline{v}$
3. $(2x-1)\underline{u}+(y+2)\underline{v}=\underline{0}$

**א3 [מקורית].** $\underline{u}$ ו-$\underline{v}$ בלתי תלויים. עבור איזה ערך של $k$ הווקטורים $\underline{u}+2\underline{v}$ ו-$3\underline{u}+k\underline{v}$ תלויים לינארית?

**א4 [מקורית].** $\underline{u}$ ו-$\underline{v}$ בלתי תלויים. נסמן $\underline{a}=\underline{u}+\underline{v}$, $\underline{b}=\underline{u}-\underline{v}$, $\underline{c}=3\underline{u}+\underline{v}$. הביעו את $\underline{c}$ כצירוף לינארי של $\underline{a}$ ו-$\underline{b}$. מה אפשר לומר על הקבוצה $\{\underline{a},\underline{b},\underline{c}\}$?

**א5 [מקורית].** במשולש $ABC$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הנקודה $P$ מקיימת $\overrightarrow{AP}=x\underline{u}+\frac{1}{4}\underline{v}$. מצאו את $x$ שעבורו $P$ נמצאת על הישר $BC$.

### רמה ב: בינוני

**ב1 [מקורית].** בפירמידה משולשת $ABCD$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$. הנקודה $P$ מקיימת $\overrightarrow{AP}=\frac{1}{2}\underline{u}+\frac{1}{3}\underline{v}+k\underline{w}$. מצאו את $k$ שעבורו $P$ נמצאת במישור $BCD$.

**ב2 [מקורית].** $\underline{u}$ ו-$\underline{v}$ בלתי תלויים. הוכיחו שגם $\underline{u}+\underline{v}$ ו-$\underline{u}-\underline{v}$ בלתי תלויים.

**ב3 [מקורית].** $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים. הביעו את $\underline{p}=4\underline{u}+3\underline{v}+5\underline{w}$ כצירוף לינארי של $\underline{u}+\underline{v}$, $\underline{v}+\underline{w}$, $\underline{u}+\underline{w}$.

**ב4 [מקורית].** בתיבה $ABCDA'B'C'D'$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. הנקודה $M$ היא אמצע המקצוע $A'D'$. הנקודה $P$ על המקצוע $BB'$ מקיימת $\overrightarrow{BP}=t\cdot\overrightarrow{BB'}$.

1. הביעו את $\overrightarrow{MP}$ בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ ו-$t$.
2. מצאו את $t$ שעבורו הווקטור $\overrightarrow{MP}$ מקביל למישור $A'BD$.

**ב5 [מקורית].** $ABCD$ מקבילית, $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הנקודה $M$ היא אמצע הצלע $BC$. הקטע $AM$ חותך את האלכסון $BD$ בנקודה $P$.

1. נמקו למה אפשר לכתוב $\overrightarrow{AP}=s\cdot\overrightarrow{AM}$ וגם $\overrightarrow{BP}=t\cdot\overrightarrow{BD}$.
2. הביעו את $\overrightarrow{AP}$ בשתי דרכים, ומצאו את $s$ ואת $t$.
3. מצאו את היחסים $AP:PM$ ו-$BP:PD$.

(זו טעימה משיעור 04, שעוסק ביחסי קטעים.)

### רמה ג: ברמת בגרות

**ג1 [בגרות].** **מקור:** קיץ תשפ"ג (2023), מועד ב', שאלון 035572, שאלה 2, סעיפים א–ב.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2023/8/HEB/35572.pdf` (עמ' 3 בקובץ).
שאר סעיפי השאלה שייכים לשיעורים מאוחרים יותר.

בפירמידה $ABCD$, המקצוע $DC$ מאונך למישור $ABC$.
הנקודה $E$ היא אמצע המקצוע $AD$.
הנקודה $F$ מקיימת: $\overrightarrow{DF}=\frac{k}{2}\cdot\overrightarrow{DB}+k\cdot\overrightarrow{DC}$, $k$ הוא פרמטר.
נסמן: $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{CD}=\underline{w}$.

א. הביעו באמצעות $\underline{u}$, $\underline{v}$, $\underline{w}$ ו-$k$ את $\overrightarrow{EF}$.

נתון: $\overrightarrow{EF}$ מקביל למישור $ABC$.

ב. מצאו את הערך של $k$.

**ג2 [מקורית].** בתיבה $ABCDA'B'C'D'$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. האלכסון $AC'$ חותך את המישור $A'BD$ בנקודה $P$.

1. נסמן $\overrightarrow{AP}=t\cdot\overrightarrow{AC'}$. הביעו את $\overrightarrow{A'P}$ בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ ו-$t$.
2. מצאו את $t$, ואת היחס $AP:PC'$.

**ג3 [מהתוכנית].** **מקור:** תוכנית הלימודים, נספח 2, דוגמה 11 ("תלות לינארית"), עמ' 21. הסרטוט שבתוכנית מתואר כאן במילים, והסימון הותאם לסימון של הקורס.

נתונה קובייה. נסמן את וקטורי אלכסוני הפאות שמוצאם מקודקוד אחד ב-$\underline{v_1}$, $\underline{v_2}$ ו-$\underline{v_3}$ (שלושה אלכסונים, אחד בכל אחת משלוש הפאות שנפגשות בקודקוד הזה).

1. האם הווקטור $\underline{v_3}$ תלוי לינארית בווקטורים $\underline{v_1}$, $\underline{v_2}$? אם כן, מצאו את הקבועים $\alpha$ ו-$\beta$ כך ש-$\underline{v_3}=\alpha\cdot\underline{v_1}+\beta\cdot\underline{v_2}$.
2. נסמן ב-$\underline{d}$ את האלכסון הראשי של הקובייה שמוצאו באותו קודקוד. האם הווקטור $\underline{d}$ תלוי לינארית בווקטורים $\underline{v_1}$, $\underline{v_2}$, $\underline{v_3}$? אם כן, מצאו את הקבועים $\alpha$, $\beta$ ו-$\gamma$ כך ש-$\underline{d}=\alpha\cdot\underline{v_1}+\beta\cdot\underline{v_2}+\gamma\cdot\underline{v_3}$.

(בתוכנית האלכסון הראשי מסומן $w$. כאן הוא מסומן $\underline{d}$ כדי שלא יתבלבל עם מקצוע.)

הדרכה: סמנו את שלושת המקצועות שיוצאים מאותו קודקוד ב-$\underline{a}$, $\underline{b}$, $\underline{c}$, והביעו בעזרתם את כל הווקטורים.

---

## פתרונות מפורטים

הפתרונות לתרגילי הבגרות ולתרגיל מהתוכנית נכתבו עבור הקורס. הם אינם פתרונות רשמיים של משרד החינוך.

### פתרון א1

1. תלויה: $3\underline{u}$ הוא כפולה של $\underline{u}$.
2. תלויה: $\underline{u}-\underline{v}=1\cdot\underline{u}+(-1)\cdot\underline{v}$. (שלושה וקטורים במישור אחד.)
3. בלתי תלויה: שלושה מקצועות מקודקוד אחד של תיבה אינם במישור אחד.
4. תלויה: הווקטור הרביעי הוא סכום שלושת האחרים. (ארבעה וקטורים במרחב תמיד תלויים.)
5. בלתי תלויה. לפי מבחן האפס: אם $s(\underline{u}+\underline{v})+t\underline{w}=\underline{0}$, אז $s\underline{u}+s\underline{v}+t\underline{w}=\underline{0}$. $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים, ולכן $s=0$ ו-$t=0$. גאומטרית: $\underline{u}+\underline{v}$ הוא אלכסון של פאה, והמקצוע $\underline{w}$ אינו מקביל לו.
6. תלויה: $\underline{0}=0\cdot\underline{u}+0\cdot\underline{v}$. כל קבוצה כזו שיש בה וקטור האפס תלויה.

### פתרון א2

$\underline{u}$, $\underline{v}$ בלתי תלויים, ולכן משווים מקדמים.

1. $x=2$ ו-$3=y-1$, כלומר $y=4$.
2. $x+y=5$ ו-$x-y=1$. מחברים: $2x=6$, $x=3$, ואז $y=2$.
3. האגף הימני הוא $0\cdot\underline{u}+0\cdot\underline{v}$. לכן $2x-1=0$ ו-$y+2=0$: $x=\frac{1}{2}$, $y=-2$. (זה מבחן האפס.)

### פתרון א3

שני וקטורים תלויים אם ורק אם אחד כפולה של השני. $\underline{u}+2\underline{v}$ אינו וקטור האפס (כי $\underline{u}$, $\underline{v}$ בלתי תלויים), ולכן התנאי הוא שקיים $\lambda$ כך ש-

$$3\underline{u}+k\underline{v}=\lambda(\underline{u}+2\underline{v})=\lambda\underline{u}+2\lambda\underline{v}.$$

משווים מקדמים: $\lambda=3$ ו-$k=2\lambda=6$.

בדיקה: $3\underline{u}+6\underline{v}=3(\underline{u}+2\underline{v})$. לכל $k\neq 6$ הווקטורים בלתי תלויים.

### פתרון א4

מחפשים $s$, $t$ כך ש-$\underline{c}=s\underline{a}+t\underline{b}$:

$$3\underline{u}+\underline{v}=s(\underline{u}+\underline{v})+t(\underline{u}-\underline{v})=(s+t)\underline{u}+(s-t)\underline{v}.$$

משווים מקדמים: $s+t=3$, $s-t=1$. מחברים: $2s=4$, $s=2$, $t=1$.

$$\underline{c}=2\underline{a}+\underline{b}.$$

הקבוצה $\{\underline{a},\underline{b},\underline{c}\}$ תלויה לינארית: $\underline{c}$ הוא צירוף של שני האחרים. (שלושה וקטורים במישור.)

### פתרון א5

$P$ על הישר $BC$ אם ורק אם $\overrightarrow{BP}=\lambda\cdot\overrightarrow{BC}$.

- $\overrightarrow{BP}=\overrightarrow{AP}-\overrightarrow{AB}=(x-1)\underline{u}+\frac{1}{4}\underline{v}$.
- $\lambda\cdot\overrightarrow{BC}=\lambda(\underline{v}-\underline{u})=-\lambda\underline{u}+\lambda\underline{v}$.

$\underline{u}$, $\underline{v}$ בלתי תלויים (צלעות של משולש). משווים: $\frac{1}{4}=\lambda$ ו-$x-1=-\lambda=-\frac{1}{4}$. לכן

$$x=\frac{3}{4}.$$

שימו לב: $\overrightarrow{AP}=\frac{3}{4}\underline{u}+\frac{1}{4}\underline{v}$, וסכום המקדמים הוא $1$.

### פתרון ב1

$P$ במישור $BCD$ אם ורק אם $\overrightarrow{BP}=s\cdot\overrightarrow{BC}+t\cdot\overrightarrow{BD}$.

- $\overrightarrow{BP}=\overrightarrow{AP}-\overrightarrow{AB}=-\frac{1}{2}\underline{u}+\frac{1}{3}\underline{v}+k\underline{w}$.
- $\overrightarrow{BC}=\underline{v}-\underline{u}$, $\overrightarrow{BD}=\underline{w}-\underline{u}$, ולכן $s\cdot\overrightarrow{BC}+t\cdot\overrightarrow{BD}=-(s+t)\underline{u}+s\underline{v}+t\underline{w}$.

$\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים (מקצועות מקודקוד אחד של פירמידה משולשת). משווים מקדמים:

$$-(s+t)=-\frac{1}{2},\qquad s=\frac{1}{3},\qquad t=k.$$

מכאן $t=\frac{1}{2}-\frac{1}{3}=\frac{1}{6}$, ולכן

$$k=\frac{1}{6}.$$

שוב סכום המקדמים של $\overrightarrow{AP}$ הוא $\frac{1}{2}+\frac{1}{3}+\frac{1}{6}=1$.

### פתרון ב2

לפי מבחן האפס. נניח ש-$s(\underline{u}+\underline{v})+t(\underline{u}-\underline{v})=\underline{0}$. מכנסים:

$$(s+t)\underline{u}+(s-t)\underline{v}=\underline{0}.$$

$\underline{u}$, $\underline{v}$ בלתי תלויים, ולכן $s+t=0$ וגם $s-t=0$. מחברים: $2s=0$, כלומר $s=0$, ואז $t=0$.

הדרך היחידה לקבל את וקטור האפס היא עם שני המקדמים $0$, ולכן $\underline{u}+\underline{v}$ ו-$\underline{u}-\underline{v}$ בלתי תלויים.

גאומטרית: אם מציירים מקבילית על $\underline{u}$ ו-$\underline{v}$, הווקטורים $\underline{u}+\underline{v}$ ו-$\underline{u}-\underline{v}$ הם שני האלכסונים שלה, והם אינם מקבילים.

### פתרון ב3

מחפשים $x$, $y$, $z$ כך ש-

$$4\underline{u}+3\underline{v}+5\underline{w}=x(\underline{u}+\underline{v})+y(\underline{v}+\underline{w})+z(\underline{u}+\underline{w})=(x+z)\underline{u}+(x+y)\underline{v}+(y+z)\underline{w}.$$

$\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים. משווים מקדמים:

$$x+z=4,\qquad x+y=3,\qquad y+z=5.$$

מחברים את שלוש המשוואות: $2(x+y+z)=12$, כלומר $x+y+z=6$. מחסרים כל משוואה בתורה: $y=6-4=2$, $z=6-3=3$, $x=6-5=1$.

$$\underline{p}=1\cdot(\underline{u}+\underline{v})+2(\underline{v}+\underline{w})+3(\underline{u}+\underline{w}).$$

בדיקה: $\underline{u}+\underline{v}+2\underline{v}+2\underline{w}+3\underline{u}+3\underline{w}=4\underline{u}+3\underline{v}+5\underline{w}$. נכון.

### פתרון ב4

1. $\overrightarrow{AM}=\overrightarrow{AA'}+\overrightarrow{A'M}=\underline{w}+\frac{1}{2}\underline{v}$ (כי $\overrightarrow{A'D'}=\underline{v}$).
   $\overrightarrow{AP}=\overrightarrow{AB}+\overrightarrow{BP}=\underline{u}+t\underline{w}$ (כי $\overrightarrow{BB'}=\underline{w}$).
   $$\overrightarrow{MP}=\overrightarrow{AP}-\overrightarrow{AM}=\underline{u}-\frac{1}{2}\underline{v}+(t-1)\underline{w}.$$
2. $\overrightarrow{MP}$ מקביל למישור $A'BD$ אם ורק אם הוא צירוף לינארי של שני וקטורים במישור שאינם מקבילים, למשל $\overrightarrow{A'B}=\underline{u}-\underline{w}$ ו-$\overrightarrow{A'D}=\underline{v}-\underline{w}$:
   $$\underline{u}-\frac{1}{2}\underline{v}+(t-1)\underline{w}=s(\underline{u}-\underline{w})+r(\underline{v}-\underline{w})=s\underline{u}+r\underline{v}-(s+r)\underline{w}.$$
   $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים. משווים מקדמים: $s=1$, $r=-\frac{1}{2}$, ו-$t-1=-(s+r)=-\frac{1}{2}$. לכן
   $$t=\frac{1}{2}.$$
   כלומר $P$ היא אמצע המקצוע $BB'$.

### פתרון ב5

1. $P$ נמצאת על הקטע $AM$, ולכן $\overrightarrow{AP}$ הוא כפולה של $\overrightarrow{AM}$. $P$ נמצאת על האלכסון $BD$, ולכן $\overrightarrow{BP}$ הוא כפולה של $\overrightarrow{BD}$. (מבחן שלוש נקודות על ישר, שיעור 02.)
2. דרך ראשונה: $\overrightarrow{AM}=\overrightarrow{AB}+\overrightarrow{BM}=\underline{u}+\frac{1}{2}\underline{v}$, ולכן
   $$\overrightarrow{AP}=s\underline{u}+\frac{s}{2}\underline{v}.$$
   דרך שנייה: $\overrightarrow{BD}=\underline{v}-\underline{u}$, ולכן
   $$\overrightarrow{AP}=\overrightarrow{AB}+\overrightarrow{BP}=\underline{u}+t(\underline{v}-\underline{u})=(1-t)\underline{u}+t\underline{v}.$$
   אלה שתי הצגות של אותו וקטור בעזרת $\underline{u}$, $\underline{v}$ הבלתי תלויים. לפי יחידות ההצגה:
   $$s=1-t,\qquad\frac{s}{2}=t.$$
   מציבים $s=2t$ בראשונה: $2t=1-t$, כלומר $t=\frac{1}{3}$ ו-$s=\frac{2}{3}$.
3. $\overrightarrow{AP}=\frac{2}{3}\overrightarrow{AM}$, ולכן $AP:PM=\frac{2}{3}:\frac{1}{3}=2:1$.
   $\overrightarrow{BP}=\frac{1}{3}\overrightarrow{BD}$, ולכן $BP:PD=\frac{1}{3}:\frac{2}{3}=1:2$.

### פתרון ג1 (קיץ תשפ"ג 2023, מועד ב', שאלה 2 סעיפים א–ב)

**א.** שימו לב לסימון: $\underline{w}=\overrightarrow{CD}$ יוצא מ-$C$, לא מ-$A$. קודם מביעים את המקצועות הדרושים:

- $\overrightarrow{AD}=\overrightarrow{AC}+\overrightarrow{CD}=\underline{v}+\underline{w}$.
- $\overrightarrow{DB}=\overrightarrow{AB}-\overrightarrow{AD}=\underline{u}-\underline{v}-\underline{w}$.
- $\overrightarrow{DC}=-\underline{w}$.

עכשיו הנקודות:

- $E$ אמצע $AD$, ולכן $\overrightarrow{ED}=\frac{1}{2}\overrightarrow{AD}=\frac{1}{2}\underline{v}+\frac{1}{2}\underline{w}$.
- $\overrightarrow{DF}=\frac{k}{2}(\underline{u}-\underline{v}-\underline{w})+k(-\underline{w})=\frac{k}{2}\underline{u}-\frac{k}{2}\underline{v}-\frac{3k}{2}\underline{w}$.

הולכים מ-$E$ דרך $D$:

$$\overrightarrow{EF}=\overrightarrow{ED}+\overrightarrow{DF}=\frac{k}{2}\underline{u}+\left(\frac{1}{2}-\frac{k}{2}\right)\underline{v}+\left(\frac{1}{2}-\frac{3k}{2}\right)\underline{w}.$$

**ב.** $\underline{u}=\overrightarrow{AB}$ ו-$\underline{v}=\overrightarrow{AC}$ נמצאים במישור $ABC$ ואינם מקבילים. הקודקוד $D$ אינו במישור $ABC$, ולכן $\underline{w}=\overrightarrow{CD}$ אינו מקביל למישור, והקבוצה $\{\underline{u},\underline{v},\underline{w}\}$ בלתי תלויה (אילו היה $\underline{w}$ צירוף של $\underline{u}$, $\underline{v}$, הנקודה $D$ הייתה במישור $ABC$).

$\overrightarrow{EF}$ מקביל למישור $ABC$, ולכן הוא צירוף לינארי של $\underline{u}$ ו-$\underline{v}$ בלבד. לפי יחידות ההצגה, המקדם של $\underline{w}$ בהצגה שמצאנו חייב להיות $0$:

$$\frac{1}{2}-\frac{3k}{2}=0\quad\Longrightarrow\quad k=\frac{1}{3}.$$

בדיקה: עבור $k=\frac{1}{3}$ מתקבל $\overrightarrow{EF}=\frac{1}{6}\underline{u}+\frac{1}{3}\underline{v}$, צירוף של $\underline{u}$, $\underline{v}$ בלבד.

הערה: בסעיפים האלה לא השתמשנו בנתון ש-$DC$ מאונך למישור $ABC$. השתמשנו רק בכך ש-$D$ אינה במישור. הנתון נדרש בסעיפים הבאים של השאלה.

### פתרון ג2

1. $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$, ולכן $\overrightarrow{AP}=t\underline{u}+t\underline{v}+t\underline{w}$ ו-
   $$\overrightarrow{A'P}=\overrightarrow{AP}-\overrightarrow{AA'}=t\underline{u}+t\underline{v}+(t-1)\underline{w}.$$
2. $P$ במישור $A'BD$, ולכן $\overrightarrow{A'P}=s\cdot\overrightarrow{A'B}+r\cdot\overrightarrow{A'D}$. עם $\overrightarrow{A'B}=\underline{u}-\underline{w}$ ו-$\overrightarrow{A'D}=\underline{v}-\underline{w}$:
   $$t\underline{u}+t\underline{v}+(t-1)\underline{w}=s\underline{u}+r\underline{v}-(s+r)\underline{w}.$$
   $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים (מקצועות מקודקוד אחד של תיבה). משווים מקדמים:
   $$s=t,\qquad r=t,\qquad t-1=-(s+r)=-2t.$$
   מהשלישית $3t=1$, כלומר
   $$t=\frac{1}{3}.$$
   $\overrightarrow{AP}=\frac{1}{3}\overrightarrow{AC'}$, ולכן $AP:PC'=\frac{1}{3}:\frac{2}{3}=1:2$.

   התוצאה אינה תלויה במידות התיבה: בכל תיבה המישור $A'BD$ חותך את האלכסון $AC'$ בשליש אורכו.

### פתרון ג3 (תוכנית הלימודים, נספח 2, דוגמה 11)

נסמן את שלושת המקצועות שיוצאים מהקודקוד ב-$\underline{a}$, $\underline{b}$, $\underline{c}$. הם בלתי תלויים (מקצועות מקודקוד אחד של קובייה). כל שניים מהם פורשים פאה, ואלכסון הפאה שיוצא מהקודקוד הוא סכומם (כלל המקבילית):

$$\underline{v_1}=\underline{a}+\underline{b},\qquad\underline{v_2}=\underline{b}+\underline{c},\qquad\underline{v_3}=\underline{a}+\underline{c}.$$

**1.** נניח ש-$\underline{v_3}=\alpha\underline{v_1}+\beta\underline{v_2}$:

$$\underline{a}+\underline{c}=\alpha(\underline{a}+\underline{b})+\beta(\underline{b}+\underline{c})=\alpha\underline{a}+(\alpha+\beta)\underline{b}+\beta\underline{c}.$$

משווים מקדמים: $\alpha=1$, $\beta=1$, $\alpha+\beta=0$. שתי הראשונות נותנות $\alpha+\beta=2$, בסתירה לשלישית. אין $\alpha$, $\beta$ מתאימים.

תשובה: **לא**. $\underline{v_3}$ אינו תלוי לינארית ב-$\underline{v_1}$, $\underline{v_2}$. (גאומטרית: $\underline{v_3}$ אינו מקביל למישור של $\underline{v_1}$ ו-$\underline{v_2}$.)

**2.** האלכסון הראשי הוא $\underline{d}=\underline{a}+\underline{b}+\underline{c}$. מחפשים $\alpha$, $\beta$, $\gamma$:

$$\underline{a}+\underline{b}+\underline{c}=\alpha(\underline{a}+\underline{b})+\beta(\underline{b}+\underline{c})+\gamma(\underline{a}+\underline{c})=(\alpha+\gamma)\underline{a}+(\alpha+\beta)\underline{b}+(\beta+\gamma)\underline{c}.$$

משווים מקדמים: $\alpha+\gamma=1$, $\alpha+\beta=1$, $\beta+\gamma=1$. מחברים: $2(\alpha+\beta+\gamma)=3$, כלומר $\alpha+\beta+\gamma=\frac{3}{2}$. מחסרים כל משוואה: $\beta=\frac{1}{2}$, $\gamma=\frac{1}{2}$, $\alpha=\frac{1}{2}$.

תשובה: **כן**.

$$\underline{d}=\frac{1}{2}\underline{v_1}+\frac{1}{2}\underline{v_2}+\frac{1}{2}\underline{v_3}.$$

דרך קצרה: $\underline{v_1}+\underline{v_2}+\underline{v_3}=2\underline{a}+2\underline{b}+2\underline{c}=2\underline{d}$.

הערה: אפשר היה לדעת מראש שהתשובה ל-2 היא "כן". ארבעה וקטורים במרחב תמיד תלויים, ו-$\underline{v_1}$, $\underline{v_2}$, $\underline{v_3}$ בלתי תלויים, ולכן פורשים את המרחב. (אי-התלות שלהם: אם $\alpha\underline{v_1}+\beta\underline{v_2}+\gamma\underline{v_3}=\underline{0}$ אז $\alpha+\gamma=0$, $\alpha+\beta=0$, $\beta+\gamma=0$, ומכאן $\alpha=\beta=\gamma=0$.)

---

## טעויות נפוצות

1. **השוואת מקדמים בלי אי-תלות.** מותר להשוות מקדמים רק כשהווקטורים בלתי תלויים. אם $\underline{v}=2\underline{u}$, מ-$s\underline{u}+t\underline{v}=\underline{0}$ לא נובע $s=t=0$. כותבים בפתרון למה הווקטורים בלתי תלויים.
2. **שכחת המשוואה השלישית.** במרחב, השוואת מקדמים נותנת שלוש משוואות. אם יש רק שני נעלמים, המשוואה השלישית היא בדיקה, ואסור לדלג עליה. אם היא נכשלת, התשובה היא "אין פתרון" (דוגמה 6).
3. **"קבוצה תלויה" אינה "כל וקטור תלוי באחרים".** מספיק וקטור אחד שהוא צירוף של האחרים.
4. **"שלושה וקטורים תמיד בלתי תלויים במרחב".** לא נכון. שלושה וקטורים שמקבילים למישור אחד תלויים, גם במרחב. למשל $\underline{u}$, $\underline{v}$, $\underline{u}+\underline{v}$.
5. **"אף זוג אינו מקביל, ולכן בלתי תלויים".** לא נכון לשלושה וקטורים. ב-$\{\underline{u},\ \underline{v},\ \underline{u}+\underline{v}\}$ אף זוג אינו מקביל, והקבוצה תלויה.
6. **וקטור האפס.** קבוצה של שני וקטורים או יותר שיש בה $\underline{0}$ תמיד תלויה.
7. **בלבול בין נקודה במישור לווקטור מקביל למישור.** כדי להראות ש-$P$ במישור $ABC$ צריך וקטור שיוצא מנקודה במישור, למשל $\overrightarrow{AP}$. צירוף לינארי של $\overrightarrow{AB}$, $\overrightarrow{AC}$ שאינו יוצא מהמישור מראה רק הקבלה.
8. **וקטורים שלא סודרו.** לפני שמשווים מקדמים מכנסים כל אגף: מקדם אחד ל-$\underline{u}$, אחד ל-$\underline{v}$, אחד ל-$\underline{w}$.
9. **סימון שאינו מקודקוד אחד.** בתרגיל ג1, $\underline{w}=\overrightarrow{CD}$ ולא $\overrightarrow{AD}$. קוראים את הסימון בזהירות.

---

## מבדק הבנה

**1.** מתי קבוצת וקטורים נקראת בלתי תלויה לינארית?

<details>
<summary>תשובה</summary>

כשאף וקטור בה אינו צירוף לינארי של הווקטורים האחרים בה. באופן שקול: הדרך היחידה לקבל מהם את וקטור האפס היא עם כל המקדמים $0$.

</details>

**2.** $\underline{u}$, $\underline{v}$ בלתי תלויים. האם $\{\underline{u},\ \underline{v},\ 2\underline{u}-3\underline{v}\}$ בלתי תלויה?

<details>
<summary>תשובה</summary>

לא. הווקטור השלישי הוא צירוף לינארי של שני הראשונים. (שלושה וקטורים במישור תמיד תלויים.)

</details>

**3.** האם ייתכנו ארבעה וקטורים בלתי תלויים במרחב? ושלושה?

<details>
<summary>תשובה</summary>

ארבעה: לא, כל ארבעה וקטורים במרחב תלויים. שלושה: כן, למשל שלושה מקצועות שיוצאים מקודקוד אחד של תיבה.

</details>

**4.** $\underline{u}$, $\underline{v}$ בלתי תלויים, ו-$(x-2)\underline{u}+(y+1)\underline{v}=\underline{0}$. מצאו את $x$ ואת $y$.

<details>
<summary>תשובה</summary>

$x-2=0$ ו-$y+1=0$, כלומר $x=2$, $y=-1$.

</details>

**5.** $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים. האם $\underline{u}+2\underline{v}+3\underline{w}$ הוא צירוף לינארי של $\underline{u}$ ו-$\underline{v}$ בלבד?

<details>
<summary>תשובה</summary>

לא. צירוף של $\underline{u}$, $\underline{v}$ בלבד הוא הצגה עם מקדם $0$ ל-$\underline{w}$. לפי יחידות ההצגה יש לווקטור רק הצגה אחת, ובה המקדם של $\underline{w}$ הוא $3$.

</details>

**6.** האם הווקטורים $2\underline{u}-4\underline{v}$ ו-$-\underline{u}+2\underline{v}$ תלויים לינארית?

<details>
<summary>תשובה</summary>

כן: $2\underline{u}-4\underline{v}=-2\cdot(-\underline{u}+2\underline{v})$. אחד כפולה של השני.

</details>

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"ב – חמש יח"ל", משרד החינוך. פרק הווקטורים, "תלות לינארית ויחידות ההצגה", סעיפים 5, 8, 9 ו-10, עמ' 4 (המספר המודפס בתחתית העמוד). ההגדרות בסעיף 1 של השיעור הן לפי סעיף 5 בתוכנית. "מבחן האפס", ההוכחות, השמות "משפט הפרישה" ו"השוואת מקדמים" והחלוקה לסעיפים הם של הקורס.
- **נספח 2 לתוכנית:** דוגמה 11 ("תלות לינארית"), עמ' 21 (תרגיל ג3). דוגמה 10 בנספח נשענת על סרטוט ולכן לא הובאה. דוגמה 12 משתמשת בווקטורים בשיעורים (קואורדינטות), שנלמדים בשיעור 07, ולכן לא הובאה כאן. דוגמה 13 שייכת לשיעור 04.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיפים 1.2.2, 1.2.5, 1.2.6, 1.2.7 ושורת שיעור 03 בסעיף ג'; רשימת השאלונים והכתובות בסעיף ה'.
- **שאלוני בגרות שצוטטו** (שאלון 035572, אתר משרד החינוך). בכל שאלה הובאו רק הסעיפים שמתאימים לשיעור:
  - קיץ תשפ"ו (2026), מועד א', שאלה 2 סעיף ג (דוגמה 4): `https://meyda.education.gov.il/sheeloney_bagrut/2026/6/HEB/35572.pdf`
  - קיץ תשפ"ג (2023), מועד ב', שאלה 2 סעיפים א–ב (תרגיל ג1): `https://meyda.education.gov.il/sheeloney_bagrut/2023/8/HEB/35572.pdf`
- **על הציטוט:** נוסח השאלות הועתק מקובצי השאלונים. הסרטוטים אינם מובאים, ובמקומם יש תיאור במילים. ברמות א ו-ב אין תרגילי בגרות: בשאלונים שנבדקו, הסעיפים שעוסקים בתלות לינארית ובהשוואת מקדמים באים אחרי סעיף הבעה ארוך, והם ברמת בגרות מלאה.
- **פתרונות:** כל הפתרונות נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/03-linear-dependence.py`). לא נמצאו פתרונות רשמיים לשאלונים (ראו מפת הקורס), ולכן הפתרונות לתרגילי הבגרות אינם פתרונות רשמיים.

**הערות ⚠ על התוכנית**

- ⚠ סעיף 5 בתוכנית מגדיר קבוצה בלתי תלויה, אבל אינו אומר מה דינה של קבוצה שיש בה וקטור אחד בלבד, ואינו מזכיר את וקטור האפס. בשיעור עסקנו בקבוצות של שני וקטורים או יותר, וציינו שקבוצה כזו שיש בה וקטור האפס תלויה. זו מסקנה מההגדרה, לא ניסוח של התוכנית.
- ⚠ סעיף 8 בתוכנית פותח ב"שלושה וקטורים שאינם תלויים לינארית" וממשיך ב"$\overrightarrow{AB}$, $\overrightarrow{AC}$ ו-$\overrightarrow{AD}$ כאשר $A$, $B$, $C$ ו-$D$ הן ארבע נקודות שאינן על אותו מישור". התוכנית אינה אומרת במפורש ששני התיאורים שקולים. בשיעור הראינו את השקילות (סעיף 3 בהסבר).
- ⚠ "מבחן האפס" (סעיף 2 בהסבר) אינו מופיע בתוכנית. הוא נובע ישירות מההגדרה שבסעיף 5, והובא כי הוכחת יחידות ההצגה (סעיף 10 בתוכנית) נשענת עליו.
- ⚠ דוגמה 11 בנספח 2 מדברת על "אלכסוני הפאות הצדדיות שמוצאם מקודקוד אחד" ומפנה לציור. בקודקוד של קובייה נפגשות שלוש פאות, ורק שתיים מהן צדדיות אם מבחינים בין בסיס לפאה צדדית. בתרגיל ג3 פירשנו: שלושה אלכסונים, אחד בכל אחת משלוש הפאות שנפגשות בקודקוד. בקובייה אין הבדל בין הפאות, ולכן הפירוש הזה הוא הטבעי.
- ⚠ סעיף 10 בתוכנית כולל "שימוש ביחידות ההצגה למציאת יחסי קטעים ולהוכחת משפטים גאומטריים". לפי מפת הקורס החלק הזה נלמד בשיעור 04. כאן הובאו רק תרגיל ב5 ותרגיל ג2 כטעימה.
