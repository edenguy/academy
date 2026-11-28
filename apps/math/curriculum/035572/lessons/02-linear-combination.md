# שיעור 02: צירוף לינארי: ישר ומישור

| | |
|---|---|
| **מספר השיעור** | 02 (`02-linear-combination`) |
| **נושא** | וקטורים, פרק "תלות לינארית ויחידות ההצגה" |
| **סעיפי התוכנית** | סעיפים 4, 6 ו-7 בפרק הווקטורים: עמ' 4 בתוכנית. במפת הקורס: 1.2.1, 1.2.3, 1.2.4 |
| **ידע מקדים** | שיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)) |
| **זמן משוער** | כ-100 דקות: כ-40 דקות קריאה ודוגמאות, כ-60 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

---

## מטרות

בסוף השיעור תדעו:

1. להגדיר צירוף לינארי של וקטורים ולזהות את המקדמים שלו.
2. להביע וקטור בצורה מישורית או בגוף כצירוף לינארי של וקטורים נתונים, גם כשיש נקודות אמצע, נקודות שמחלקות קטע ביחס נתון ופרמטר.
3. להסביר למה הווקטורים מהצורה $a\cdot\overrightarrow{AB}$ הם בדיוק הווקטורים שעל הישר $AB$ או על ישר מקביל לו, ולהשתמש בכך כדי להוכיח שישרים מקבילים ושנקודות נמצאות על ישר אחד.
4. להסביר למה הצירופים הלינאריים של $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ הם בדיוק הווקטורים שבמישור $ABC$ או במישור מקביל לו, ולהשתמש בכך כדי להראות שנקודה נמצאת במישור.
5. להשתמש בצירוף לינארי בבעיה פיזיקלית פשוטה של העתק ומהירות.

---

## ידע מקדים

משיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)) נשתמש בכל אלה:

- סימון: $\overrightarrow{AB}$ וקטור מ-$A$ ל-$B$; $\underline{u}$ שם של וקטור; $|\underline{u}|$ הגודל שלו.
- כלל המשולש $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$, והכלל "סוף פחות התחלה": $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$.
- כפל בסקלר: ל-$t\underline{u}$ יש גודל $|t|\cdot|\underline{u}|$, והוא בכיוון $\underline{u}$ אם $t>0$ ובכיוון ההפוך אם $t<0$.
- חוקי החיבור והכפל בסקלר, שמאפשרים לפתוח סוגריים ולכנס איברים.
- "ללכת במסלול": וקטור שווה לסכום הווקטורים שלאורך מסלול מהזנב שלו אל הראש שלו.

---

## הסבר מלא

### 1. מהו צירוף לינארי

בשיעור 01 קיבלנו שוב ושוב ביטויים כמו $\underline{u}+\underline{v}$, $\underline{v}-\underline{u}$ או $\underline{u}+\underline{v}+\frac{1}{2}\underline{w}$. לביטוי כזה יש שם.

**הגדרה.** **צירוף לינארי** של הווקטורים $\underline{u_1},\underline{u_2},\dots,\underline{u_n}$ הוא כל וקטור מהצורה

$$t_1\underline{u_1}+t_2\underline{u_2}+\dots+t_n\underline{u_n},$$

כאשר $t_1,t_2,\dots,t_n$ הם סקלרים (מספרים ממשיים). הסקלרים נקראים **המקדמים** של הצירוף.

כלומר: מותר לכפול כל וקטור במספר, ומותר לחבר. אלה שתי הפעולות היחידות.

דוגמאות:

- $3\underline{u}-2\underline{v}$ הוא צירוף לינארי של $\underline{u}$ ו-$\underline{v}$, עם המקדמים $3$ ו-$-2$.
- $\underline{v}-\underline{u}$ הוא צירוף לינארי של $\underline{u}$ ו-$\underline{v}$, עם המקדמים $-1$ ו-$1$.
- $\frac{1}{2}\underline{u}$ הוא צירוף לינארי של $\underline{u}$ לבדו. הוא גם צירוף לינארי של $\underline{u}$ ו-$\underline{v}$: $\frac{1}{2}\underline{u}+0\cdot\underline{v}$. מקדם יכול להיות $0$.
- וקטור האפס הוא צירוף לינארי של כל קבוצת וקטורים: לוקחים את כל המקדמים $0$.

"להביע את $\overrightarrow{EM}$ באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$", הניסוח שמופיע בשאלוני הבגרות, פירושו בדיוק זה: לכתוב את $\overrightarrow{EM}$ כצירוף לינארי של $\underline{u}$, $\underline{v}$, $\underline{w}$.

בשיעור הזה נשאל שתי שאלות. אילו וקטורים אפשר לקבל כצירוף לינארי של וקטור **אחד**? ואילו וקטורים אפשר לקבל כצירוף לינארי של **שניים**? התשובות הן גאומטריות: ישר, ומישור.

### 2. וקטור אחד: הישר

צירוף לינארי של וקטור אחד $\overrightarrow{AB}$ הוא פשוט כפולה שלו: $a\cdot\overrightarrow{AB}$.

**מה פירוש "וקטור נמצא על ישר"?** וקטור אינו קשור למקום (שיעור 01), ולכן צריך לדייק. נאמר שווקטור **נמצא על ישר** אם אפשר לצייר אותו כך שהזנב והראש שלו על הישר. וקטור שנמצא על ישר $\ell$ או על ישר מקביל ל-$\ell$ נקרא בקיצור וקטור **מקביל** ל-$\ell$.

**משפט הישר.** יהיו $A$ ו-$B$ שתי נקודות שונות.

1. לכל סקלר $a\neq 0$, הווקטור $a\cdot\overrightarrow{AB}$ נמצא על הישר $AB$ או על ישר מקביל לו.
2. להפך: כל וקטור (שאינו וקטור האפס) שנמצא על הישר $AB$ או על ישר מקביל לו הוא מהצורה $a\cdot\overrightarrow{AB}$, עבור סקלר אחד ויחיד $a\neq 0$.

**הסבר.**

1. לפי הגדרת הכפל בסקלר, כיוונו של $a\cdot\overrightarrow{AB}$ הוא כיוון $\overrightarrow{AB}$ או הכיוון ההפוך. אם מציירים אותו מהנקודה $A$, הוא מונח על הישר $AB$. אם מציירים אותו מנקודה אחרת, הוא מונח על הישר שעובר דרכה ומקביל ל-$AB$.
2. יהי $\underline{p}\neq\underline{0}$ וקטור מקביל לישר $AB$. הכיוון שלו הוא כיוון $\overrightarrow{AB}$ או הכיוון ההפוך. נסמן $r=\dfrac{|\underline{p}|}{|\overrightarrow{AB}|}$ (מותר לחלק: $A\neq B$, ולכן $|\overrightarrow{AB}|\neq 0$). אם הכיוון זהה, $\underline{p}=r\cdot\overrightarrow{AB}$: לשני האגפים אותו גודל ואותו כיוון. אם הכיוון הפוך, $\underline{p}=-r\cdot\overrightarrow{AB}$. אין סקלר אחר שמתאים, כי הגודל קובע את $|a|$ והכיוון קובע את הסימן.

אם $a=0$ מתקבל וקטור האפס. הוא כפולה של כל וקטור, ואין לו כיוון, ולכן המשפט מנוסח עבור $a\neq 0$.

מהמשפט נובעים שלושה כלים שנשתמש בהם כל הזמן.

**כלי 1: מבחן ההקבלה.** אם $\overrightarrow{PQ}=t\cdot\overrightarrow{AB}$ עבור $t\neq 0$, אז הישר $PQ$ מקביל לישר $AB$ או מתלכד איתו, ו-$|\overrightarrow{PQ}|=|t|\cdot|\overrightarrow{AB}|$. המקדם $t$ נותן גם את יחס האורכים.

**כלי 2: מבחן שלוש נקודות על ישר אחד.** יהיו $P$, $Q$ שתי נקודות שונות. הנקודה $R$ נמצאת על הישר $PQ$ אם ורק אם קיים סקלר $t$ כך ש-

$$\overrightarrow{PR}=t\cdot\overrightarrow{PQ}.$$

למה? אם $\overrightarrow{PR}=t\cdot\overrightarrow{PQ}$, הווקטור $\overrightarrow{PR}$ מקביל לישר $PQ$ והוא יוצא מהנקודה $P$ שעל הישר. דרך $P$ עובר רק ישר אחד שמקביל ל-$PQ$, והוא הישר $PQ$ עצמו. לכן $R$ עליו. ולהפך, אם $R$ על הישר $PQ$, הווקטור $\overrightarrow{PR}$ נמצא על הישר הזה, ולפי משפט הישר הוא כפולה של $\overrightarrow{PQ}$ (ואם $R=P$, לוקחים $t=0$).

שימו לב לנקודה המשותפת $P$: בלי נקודה משותפת, כפולה מוכיחה רק הקבלה.

**כלי 3: המקדם אומר איפה הנקודה.** אם $\overrightarrow{PR}=t\cdot\overrightarrow{PQ}$:

| ערך $t$ | מקום הנקודה $R$ |
|---|---|
| $t<0$ | על המשך הקטע, מעבר ל-$P$ |
| $t=0$ | $R=P$ |
| $0<t<1$ | בין $P$ ל-$Q$ |
| $t=\frac{1}{2}$ | אמצע הקטע $PQ$ |
| $t=1$ | $R=Q$ |
| $t>1$ | על המשך הקטע, מעבר ל-$Q$ |

ובכל מקרה $PR=|t|\cdot PQ$.

**מיחס למקדם.** אם $D$ נמצאת על הקטע $BC$ ומחלקת אותו כך ש-$BD:DC=m:n$, אז $BD$ הוא $m$ חלקים מתוך $m+n$ החלקים של $BC$, ולכן

$$\overrightarrow{BD}=\frac{m}{m+n}\cdot\overrightarrow{BC}.$$

למשל, אם $BD:DC=2:3$ אז $\overrightarrow{BD}=\frac{2}{5}\overrightarrow{BC}$. ונתון כמו $SE=\frac{3}{4}\cdot SD$ עם $E$ על הקטע $SD$ פירושו $\overrightarrow{SE}=\frac{3}{4}\overrightarrow{SD}$.

### 3. שני וקטורים: המישור

עכשיו לוקחים שני וקטורים שאינם על ישר אחד.

**מה פירוש "וקטור במישור"?** בדומה לישר: וקטור **נמצא במישור** אם אפשר לצייר אותו כך שהזנב והראש שלו במישור. וקטור שנמצא במישור $\pi$ או במישור מקביל ל-$\pi$ נקרא בקיצור וקטור **מקביל** ל-$\pi$.

**משפט המישור.** יהיו $A$, $B$, $C$ שלוש נקודות שאינן על ישר אחד. וקטור הוא צירוף לינארי של $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ **אם ורק אם** הוא נמצא במישור $ABC$ או במישור מקביל לו.

**הסבר.** שלוש נקודות שאינן על ישר אחד קובעות מישור אחד, המישור $ABC$.

*כיוון ראשון: כל צירוף לינארי נמצא במישור.* נתבונן בווקטור $s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$ ונצייר אותו מהנקודה $A$. קודם הולכים $s\cdot\overrightarrow{AB}$: זו הליכה לאורך הישר $AB$, ומגיעים לנקודה $Q$ שעליו. משם הולכים $t\cdot\overrightarrow{AC}$: זו הליכה לאורך הישר שעובר דרך $Q$ ומקביל ל-$AC$, ומגיעים לנקודה $P$. שני הישרים האלה מוכלים במישור $ABC$, ולכן $P$ במישור, והווקטור $\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$ נמצא במישור $ABC$. אם מציירים את אותו וקטור מנקודה שמחוץ למישור, הוא נמצא במישור מקביל.

*כיוון שני: כל וקטור במישור הוא צירוף לינארי.* יהי וקטור במישור $ABC$ או במישור מקביל לו. מעתיקים אותו כך שזנבו ב-$A$, וראשו הוא נקודה $P$ במישור $ABC$. מעבירים דרך $P$ ישר מקביל ל-$AC$. הישר הזה נמצא במישור $ABC$ ואינו מקביל ל-$AB$ (כי $AB$ ו-$AC$ אינם מקבילים), ולכן הוא חותך את הישר $AB$ בנקודה $Q$. עכשיו

$$\overrightarrow{AP}=\overrightarrow{AQ}+\overrightarrow{QP}.$$

הווקטור $\overrightarrow{AQ}$ נמצא על הישר $AB$, ולכן $\overrightarrow{AQ}=s\cdot\overrightarrow{AB}$. הווקטור $\overrightarrow{QP}$ נמצא על ישר מקביל ל-$AC$, ולכן $\overrightarrow{QP}=t\cdot\overrightarrow{AC}$. (אם אחד מהם הוא וקטור האפס, המקדם שלו $0$.) קיבלנו $\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$.

התמונה שכדאי לזכור: $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ הם כמו שני צירים אלכסוניים במישור, ו-$s$, $t$ הם "כמה ללכת" בכל אחד מהם.

**כלי 4: מבחן נקודה במישור.** יהיו $A$, $B$, $C$ שלוש נקודות שאינן על ישר אחד. הנקודה $P$ נמצאת במישור $ABC$ אם ורק אם קיימים סקלרים $s$, $t$ כך ש-

$$\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}.$$

שוב, הנקודה המשותפת $A$ חשובה: הצירוף מוכיח שהווקטור מקביל למישור, והזנב $A$ שבמישור מוכיח שהוא ממש בתוכו.

**כלי 5: וקטור מקביל למישור.** וקטור מקביל למישור $ABC$ אם ורק אם הוא צירוף לינארי של $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$. אפשר לקחת במקומם כל שני וקטורים במישור שאינם על ישר אחד.

**מה עוד לא יודעים?** בשיעור הזה נראה שנקודה **כן** במישור על ידי כך שנמצא את $s$ ואת $t$. כדי לקבוע שנקודה **אינה** במישור, או כדי למצוא פרמטר מתוך תנאי כזה, צריך לדעת שאין דרך אחרת לכתוב את אותו וקטור. זו יחידות ההצגה, והיא הנושא של שיעור 03 ([`03-linear-dependence.md`](03-linear-dependence.md)).

### 4. צירופים לינאריים בבעיות גאומטריות

השיטה היא השיטה משיעור 01, עם תוספות:

1. **בוחרים מסלול** מהזנב אל הראש, לאורך קטעים ידועים.
2. **נקודת אמצע:** אם $M$ אמצע $PQ$ אז $\overrightarrow{PM}=\frac{1}{2}\overrightarrow{PQ}$.
3. **נקודה שמחלקת קטע:** מתרגמים את היחס למקדם, כמו בסעיף 2.
4. **פרמטר:** מתייחסים אליו כאל מספר רגיל. המקדמים בתשובה יהיו ביטויים בפרמטר.
5. **מסדרים** את התשובה: מקדם אחד לכל וקטור.

**נוסחת האמצע.** אם $M$ אמצע הקטע $BC$, אז לכל נקודה $A$:

$$\overrightarrow{AM}=\frac{1}{2}\overrightarrow{AB}+\frac{1}{2}\overrightarrow{AC}.$$

הוכחה: $\overrightarrow{AM}=\overrightarrow{AB}+\frac{1}{2}\overrightarrow{BC}=\overrightarrow{AB}+\frac{1}{2}(\overrightarrow{AC}-\overrightarrow{AB})=\frac{1}{2}\overrightarrow{AB}+\frac{1}{2}\overrightarrow{AC}$. (זה תרגיל ב1 משיעור 01.)

### 5. צירופים לינאריים בבעיות פיזיקליות

כפל בסקלר מופיע בפיזיקה בכל פעם שגודל וקטורי נכפל במספר. הדוגמה הפשוטה ביותר: גוף שנע במהירות קבועה $\underline{v}$ במשך זמן $t$ עובר העתק $t\cdot\underline{v}$. אם הוא נע זמן $t_1$ במהירות $\underline{v_1}$ ואחר כך זמן $t_2$ במהירות $\underline{v_2}$, ההעתק הכולל הוא הצירוף הלינארי

$$t_1\underline{v_1}+t_2\underline{v_2}.$$

המקדמים כאן הם זמנים. (היחידות מסתדרות: שעות כפול קילומטרים לשעה נותן קילומטרים.) ראו דוגמה 6 ותרגיל ב5.

---

## דוגמאות פתורות

### דוגמה 1 [מקורית]: נקודה שמחלקת צלע

במשולש $ABC$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הנקודה $D$ על הצלע $BC$ מקיימת $BD:DC=1:2$, והנקודה $E$ היא אמצע הקטע $AD$. הביעו בעזרת $\underline{u}$ ו-$\underline{v}$ את $\overrightarrow{AD}$, $\overrightarrow{AE}$, $\overrightarrow{BE}$, $\overrightarrow{CE}$.

**פתרון.**

- $\overrightarrow{BC}=\underline{v}-\underline{u}$. היחס $1:2$ אומר ש-$\overrightarrow{BD}=\frac{1}{3}\overrightarrow{BC}=\frac{1}{3}(\underline{v}-\underline{u})$.
- $\overrightarrow{AD}=\overrightarrow{AB}+\overrightarrow{BD}=\underline{u}+\frac{1}{3}\underline{v}-\frac{1}{3}\underline{u}=\frac{2}{3}\underline{u}+\frac{1}{3}\underline{v}$.
- $\overrightarrow{AE}=\frac{1}{2}\overrightarrow{AD}=\frac{1}{3}\underline{u}+\frac{1}{6}\underline{v}$.
- $\overrightarrow{BE}=\overrightarrow{BA}+\overrightarrow{AE}=-\underline{u}+\frac{1}{3}\underline{u}+\frac{1}{6}\underline{v}=-\frac{2}{3}\underline{u}+\frac{1}{6}\underline{v}$.
- $\overrightarrow{CE}=\overrightarrow{CA}+\overrightarrow{AE}=-\underline{v}+\frac{1}{3}\underline{u}+\frac{1}{6}\underline{v}=\frac{1}{3}\underline{u}-\frac{5}{6}\underline{v}$.

שימו לב ל-$\overrightarrow{AD}=\frac{2}{3}\underline{u}+\frac{1}{3}\underline{v}$: הנקודה $D$ קרובה יותר ל-$B$, והמקדם של $\underline{u}=\overrightarrow{AB}$ גדול יותר. סכום המקדמים הוא $1$.

### דוגמה 2 [מקורית]: קטע אמצעים במשולש

במשולש $ABC$ הנקודה $M$ היא אמצע $AB$ והנקודה $N$ היא אמצע $AC$. הוכיחו ש-$MN$ מקביל ל-$BC$ ושאורכו חצי מאורך $BC$.

**פתרון.** נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. אז $\overrightarrow{AM}=\frac{1}{2}\underline{u}$ ו-$\overrightarrow{AN}=\frac{1}{2}\underline{v}$, ולכן

$$\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=\frac{1}{2}\underline{v}-\frac{1}{2}\underline{u}=\frac{1}{2}(\underline{v}-\underline{u})=\frac{1}{2}\overrightarrow{BC}.$$

לפי מבחן ההקבלה (כלי 1), הישר $MN$ מקביל לישר $BC$ או מתלכד איתו. הוא אינו מתלכד איתו, כי $M$ נמצאת על הצלע $AB$ ואינה $B$, ולכן אינה על הישר $BC$. ולכן $MN\parallel BC$ ו-$MN=\frac{1}{2}BC$.

שורה אחת של חישוב הוכיחה גם הקבלה וגם יחס אורכים.

### דוגמה 3 [מקורית]: שלוש נקודות על ישר אחד

$ABCD$ מקבילית. מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הנקודה $P$ על האלכסון $AC$ מקיימת $\overrightarrow{AP}=\frac{1}{3}\overrightarrow{AC}$, והנקודה $M$ היא אמצע הצלע $AB$. הוכיחו שהנקודות $D$, $P$, $M$ על ישר אחד, ומצאו את היחס $DP:PM$.

**פתרון.** מביעים שני וקטורים שיוצאים מאותה נקודה, $D$:

- $\overrightarrow{AC}=\underline{u}+\underline{v}$, ולכן $\overrightarrow{AP}=\frac{1}{3}\underline{u}+\frac{1}{3}\underline{v}$ ו-$\overrightarrow{DP}=\overrightarrow{AP}-\overrightarrow{AD}=\frac{1}{3}\underline{u}+\frac{1}{3}\underline{v}-\underline{v}=\frac{1}{3}\underline{u}-\frac{2}{3}\underline{v}$.
- $\overrightarrow{DM}=\overrightarrow{AM}-\overrightarrow{AD}=\frac{1}{2}\underline{u}-\underline{v}$.

משווים: $\frac{2}{3}\overrightarrow{DM}=\frac{2}{3}\cdot\frac{1}{2}\underline{u}-\frac{2}{3}\underline{v}=\frac{1}{3}\underline{u}-\frac{2}{3}\underline{v}$. כלומר

$$\overrightarrow{DP}=\frac{2}{3}\cdot\overrightarrow{DM}.$$

לפי כלי 2, הנקודה $P$ על הישר $DM$. המקדם $\frac{2}{3}$ בין $0$ ל-$1$, ולכן $P$ בין $D$ ל-$M$ (כלי 3), ו-$DP=\frac{2}{3}DM$. נשאר $PM=\frac{1}{3}DM$, ולכן

$$DP:PM=\frac{2}{3}:\frac{1}{3}=2:1.$$

איך מוצאים את המקדם $\frac{2}{3}$? משווים את המקדמים של $\underline{u}$: $\frac{1}{3}=t\cdot\frac{1}{2}$ נותן $t=\frac{2}{3}$. אחר כך **חייבים לבדוק** שאותו $t$ מתאים גם למקדמים של $\underline{v}$: $\frac{2}{3}\cdot(-1)=-\frac{2}{3}$. מתאים.

### דוגמה 4 [מקורית]: נקודה במישור

בתיבה $ABCDA'B'C'D'$ (הבסיס התחתון $ABCD$, והקודקוד $A'$ מעל $A$ וכן הלאה) מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. הנקודה $E$ היא אמצע המקצוע $BB'$, והנקודה $F$ היא אמצע המקצוע $DD'$. הוכיחו שהקודקוד $C'$ נמצא במישור $AEF$.

**פתרון.** לפי כלי 4 מספיק לכתוב את $\overrightarrow{AC'}$ כצירוף לינארי של $\overrightarrow{AE}$ ו-$\overrightarrow{AF}$.

- $\overrightarrow{AE}=\overrightarrow{AB}+\overrightarrow{BE}=\underline{u}+\frac{1}{2}\underline{w}$.
- $\overrightarrow{AF}=\overrightarrow{AD}+\overrightarrow{DF}=\underline{v}+\frac{1}{2}\underline{w}$.
- $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$.

מחברים: $\overrightarrow{AE}+\overrightarrow{AF}=\underline{u}+\underline{v}+\underline{w}=\overrightarrow{AC'}$. כלומר

$$\overrightarrow{AC'}=1\cdot\overrightarrow{AE}+1\cdot\overrightarrow{AF}.$$

הנקודות $A$, $E$, $F$ אינן על ישר אחד, והווקטור $\overrightarrow{AC'}$ יוצא מ-$A$ והוא צירוף לינארי של $\overrightarrow{AE}$ ו-$\overrightarrow{AF}$. לכן $C'$ במישור $AEF$.

יותר מזה: $\overrightarrow{AC'}=\overrightarrow{AE}+\overrightarrow{AF}$ אומר ש-$\overrightarrow{EC'}=\overrightarrow{AF}$, ולכן המרובע $AEC'F$ הוא מקבילית.

### דוגמה 5 [בגרות]: תיבה, שלושה וקטורים

**מקור:** קיץ תשפ"ו (2026), מועד א', שאלון 035572, שאלה 2, סעיפים א–ב.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2026/6/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. סעיף ג של השאלה מובא בשיעור 03, וסעיפים ד–ה שייכים לשיעורים מאוחרים יותר.

נתונה תיבה $ABCDA'B'C'D'$ (בסרטוט: הבסיס התחתון $ABCD$, והקודקודים $A'$, $B'$, $C'$, $D'$ מעל $A$, $B$, $C$, $D$ בהתאמה).
נסמן: $\overrightarrow{AD}=\underline{u}$, $\overrightarrow{AB}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$.
הנקודה $E$ היא אמצע המקצוע $BB'$.

א. הביעו את $\overrightarrow{EA}$ ו-$\overrightarrow{EC}$ באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$.

הנקודה $M$ מקיימת $\overrightarrow{BM}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}+\frac{1}{12}\underline{w}$.

ב. הביעו את $\overrightarrow{EM}$ באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$.

**פתרון.** שימו לב לסימון: כאן $\underline{u}=\overrightarrow{AD}$ ו-$\underline{v}=\overrightarrow{AB}$, הפוך מהדוגמאות הקודמות. תמיד קוראים את הסימון מהשאלה.

$E$ אמצע $BB'$ ו-$\overrightarrow{BB'}=\overrightarrow{AA'}=\underline{w}$, ולכן $\overrightarrow{BE}=\frac{1}{2}\underline{w}$ ו-$\overrightarrow{EB}=-\frac{1}{2}\underline{w}$.

א. הולכים מ-$E$ דרך $B$:

$$\overrightarrow{EA}=\overrightarrow{EB}+\overrightarrow{BA}=-\frac{1}{2}\underline{w}-\underline{v}=-\underline{v}-\frac{1}{2}\underline{w}.$$

$$\overrightarrow{EC}=\overrightarrow{EB}+\overrightarrow{BC}=-\frac{1}{2}\underline{w}+\underline{u}=\underline{u}-\frac{1}{2}\underline{w}.$$

(השתמשנו ב-$\overrightarrow{BC}=\overrightarrow{AD}=\underline{u}$.)

ב. שוב דרך $B$:

$$\overrightarrow{EM}=\overrightarrow{EB}+\overrightarrow{BM}=-\frac{1}{2}\underline{w}+\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}+\frac{1}{12}\underline{w}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}-\frac{5}{12}\underline{w}.$$

חישוב המקדם של $\underline{w}$: $-\frac{1}{2}+\frac{1}{12}=-\frac{6}{12}+\frac{1}{12}=-\frac{5}{12}$.

### דוגמה 6 [מקורית]: העתק של מטוס

מטוס טס שעתיים במהירות קבועה $\underline{u}$ ואחר כך שלוש שעות במהירות קבועה $\underline{v}$.

א. הביעו את ההעתק הכולל בעזרת $\underline{u}$ ו-$\underline{v}$.
ב. נתון ש-$\underline{u}$ היא $300$ קמ"ש מזרחה ו-$\underline{v}$ היא $200$ קמ"ש צפונה. מהו המרחק של המטוס מנקודת המוצא בסוף הטיסה, ובאיזה כיוון הוא נמצא ממנה? איזו דרך הוא עבר?

**פתרון.**

א. ההעתק בקטע הראשון הוא $2\underline{u}$ ובקטע השני $3\underline{v}$. ההעתק הכולל: $2\underline{u}+3\underline{v}$.

ב. $2\underline{u}$ הוא $600$ ק"מ מזרחה, ו-$3\underline{v}$ הוא $600$ ק"מ צפונה. שני הווקטורים מאונכים, ולכן

$$|2\underline{u}+3\underline{v}|=\sqrt{600^2+600^2}=600\sqrt{2}\approx 848.5 \text{ ק"מ}.$$

שני הניצבים שווים, ולכן הכיוון הוא $45^\circ$ צפונה מהמזרח (צפון-מזרח). הדרך שהמטוס עבר היא $600+600=1200$ ק"מ. היא ארוכה מגודל ההעתק.

---

## תרגול מדורג

### רמה א: בסיסי

**א1 [מקורית].** נתון $\underline{p}=2\underline{u}-\underline{v}$ ו-$\underline{q}=\underline{u}+3\underline{v}$.

1. הביעו את $3\underline{p}-2\underline{q}$ כצירוף לינארי של $\underline{u}$ ו-$\underline{v}$.
2. הביעו את $\underline{p}+\underline{q}$ כצירוף לינארי של $\underline{u}$ ו-$\underline{v}$.
3. הביעו את $\underline{u}$ ואת $\underline{v}$ כצירופים לינאריים של $\underline{p}$ ו-$\underline{q}$.

**א2 [מקורית].** $A$ ו-$B$ נקודות שונות, ו-$\overrightarrow{AB}=\underline{u}$. הנקודה $M$ היא אמצע הקטע $AB$. הנקודה $P$ מקיימת $\overrightarrow{AP}=\frac{1}{4}\overrightarrow{AB}$. הנקודה $Q$ נמצאת על המשך הקטע $AB$ מעבר ל-$B$, כך ש-$BQ=AB$.
הביעו בעזרת $\underline{u}$ את $\overrightarrow{AM}$, $\overrightarrow{AQ}$, $\overrightarrow{PB}$, $\overrightarrow{PM}$, $\overrightarrow{QM}$, $\overrightarrow{QP}$.

**א3 [מקורית].** נתון $|\overrightarrow{AB}|=4$. הנקודות $P$, $Q$ אינן על הישר $AB$.

1. נתון $\overrightarrow{PQ}=-3\cdot\overrightarrow{AB}$. מה אפשר לומר על הישרים $PQ$ ו-$AB$? מהו אורך הקטע $PQ$? האם $\overrightarrow{PQ}$ ו-$\overrightarrow{AB}$ באותו כיוון?
2. נתון $\overrightarrow{AR}=\frac{1}{2}\cdot\overrightarrow{AB}$. איפה נמצאת $R$, ומהו אורך הקטע $AR$?

**א4 [מקורית].** $ABCD$ מקבילית, $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הנקודה $M$ היא אמצע הצלע $CD$, והנקודה $N$ על הצלע $BC$ מקיימת $\overrightarrow{BN}=\frac{1}{3}\overrightarrow{BC}$. הביעו בעזרת $\underline{u}$ ו-$\underline{v}$ את $\overrightarrow{AM}$, $\overrightarrow{AN}$, $\overrightarrow{MN}$.

**א5 [בגרות].** **מקור:** קיץ תשפ"ה (2025), מועד א', שאלון 035572, שאלה 2, סעיף א.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2025/6/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. שאר סעיפי השאלה שייכים לשיעורים מאוחרים יותר.

נתונה פירמידה $SABCD$ שבסיסה $ABCD$ הוא מקבילית. $SA$ הוא גובה הפירמידה. הנקודה $M$ היא אמצע האלכסון $BD$.
נסמן: $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AS}=\underline{w}$.

א. הביעו באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$ את הווקטור $\overrightarrow{SM}$.

### רמה ב: בינוני

**ב1 [מקורית].** במשולש $ABC$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הנקודה $D$ על הצלע $AB$ מקיימת $\overrightarrow{AD}=\frac{2}{3}\overrightarrow{AB}$, והנקודה $E$ על הצלע $AC$ מקיימת $\overrightarrow{AE}=\frac{2}{3}\overrightarrow{AC}$. הוכיחו ש-$DE\parallel BC$ ומצאו את היחס $DE:BC$.

**ב2 [מקורית].** במשולש $ABC$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הנקודה $P$ מקיימת $\overrightarrow{AP}=2\underline{u}-\underline{v}$.

1. הביעו את $\overrightarrow{BP}$ בעזרת $\underline{u}$ ו-$\underline{v}$.
2. הוכיחו ש-$P$ נמצאת על הישר $BC$, וקבעו איפה היא נמצאת ביחס ל-$B$ ול-$C$.

**ב3 [בגרות].** **מקור:** קיץ תשפ"ד (2024), מועד ב', שאלון 035572, שאלה 2, סעיף א.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2024/8/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. שאר סעיפי השאלה שייכים לשיעורים מאוחרים יותר.

נתונה פירמידה $SABCD$ שבסיסה $ABCD$ הוא ריבוע. הנקודה $E$ היא מפגש אלכסוני הבסיס, והנקודה $F$ היא אמצע המקצוע $BC$.
נסמן: $\overrightarrow{SE}=\underline{u}$, $\overrightarrow{SF}=\underline{v}$, $\overrightarrow{SB}=\underline{w}$.

א. הביעו באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$ את הווקטורים $\overrightarrow{BC}$ ו-$\overrightarrow{DC}$.

**ב4 [מקורית].** בפירמידה משולשת $ABCD$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$. הנקודה $P$ מקיימת $\overrightarrow{AP}=\frac{1}{6}\underline{u}+\frac{1}{3}\underline{v}+\frac{1}{2}\underline{w}$.

1. הביעו בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ את $\overrightarrow{BC}$, $\overrightarrow{BD}$, $\overrightarrow{BP}$.
2. הראו ש-$\overrightarrow{BP}=\frac{1}{3}\overrightarrow{BC}+\frac{1}{2}\overrightarrow{BD}$, והסיקו שהנקודה $P$ נמצאת במישור $BCD$.

**ב5 [מקורית].** סירה מפליגה שעתיים כשהמנוע פועל, ואחר כך המנוע כבה והיא נסחפת עם הזרם שעה אחת. מהירות הסירה ביחס למים כשהמנוע פועל היא $\underline{b}$, ומהירות הזרם היא $\underline{c}$. שתיהן קבועות.

1. הביעו את ההעתק הכולל של הסירה ביחס לקרקע כצירוף לינארי של $\underline{b}$ ו-$\underline{c}$.
2. נתון ש-$\underline{b}$ היא $10$ קמ"ש צפונה ו-$\underline{c}$ היא $5$ קמ"ש מזרחה. מהו המרחק של הסירה מנקודת המוצא בסוף, ובאיזה כיוון היא נמצאת ממנה?

### רמה ג: ברמת בגרות

**ג1 [בגרות].** **מקור:** קיץ תשפ"ו (2026), מועד ב', שאלון 035572, שאלה 2, סעיף א.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2026/8/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. שאר סעיפי השאלה שייכים לשיעורים מאוחרים יותר.

נתונה פירמידה $SABCD$ שבסיסה $ABCD$ הוא ריבוע. המקצוע $AS$ הוא גובה בפירמידה. אורך המקצוע $AS$ שווה לאורך צלע הריבוע $ABCD$.
הנקודה $E$ נמצאת על המקצוע $SD$ כך ש-$SE=\frac{3}{4}\cdot SD$.
הנקודה $N$ מקיימת: $\overrightarrow{SN}=k\cdot\overrightarrow{SC}$. $k$ הוא פרמטר.
נסמן: $\overrightarrow{AD}=\underline{u}$, $\overrightarrow{AB}=\underline{v}$, $\overrightarrow{AS}=\underline{w}$.

א. הביעו באמצעות $\underline{u}$, $\underline{v}$, $\underline{w}$ ו-$k$ את הווקטור $\overrightarrow{EN}$.

**ג2 [בגרות].** **מקור:** קיץ תשפ"ה (2025), מועד ב', שאלון 035572, שאלה 2, סעיף א (תת-סעיפים 1 ו-2).
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2025/8/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. שאר סעיפי השאלה שייכים לשיעורים מאוחרים יותר.

נתונה מנסרה ישרה $AOBA'O'B'$ שבסיסה $AOB$ הוא משולש ישר זווית, $\sphericalangle AOB=90^\circ$ (בסרטוט: הבסיס התחתון $AOB$, והקודקודים $A'$, $O'$, $B'$ מעל $A$, $O$, $B$ בהתאמה).
הנקודה $K$ היא אמצע המקצוע $AB$.
הנקודה $E$ נמצאת על הקטע $O'B$ כך ש-$\overrightarrow{O'E}=\frac{1}{3}\cdot\overrightarrow{O'B}$.
הנקודה $N$ נמצאת על הקטע $AE$ כך ש-$\overrightarrow{AN}=\frac{3}{4}\cdot\overrightarrow{AE}$.
נסמן: $\overrightarrow{OA}=\underline{u}$, $\overrightarrow{OB}=\underline{v}$, $\overrightarrow{OO'}=\underline{w}$.

א. (1) הביעו באמצעות $\underline{u}$, $\underline{v}$, $\underline{w}$ את $\overrightarrow{O'N}$.
(2) הוכיחו כי הנקודות $O'$, $N$, $K$ נמצאות על ישר אחד, ומצאו את היחס בין $O'K$ ובין $O'N$.

**ג3 [מקורית].** בפירמידה משולשת $ABCD$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$. הנקודות $M$ ו-$N$ הן אמצעי המקצועות $AB$ ו-$CD$, והנקודות $P$ ו-$Q$ הן אמצעי המקצועות $AC$ ו-$BD$.

1. הביעו בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ את $\overrightarrow{MP}$ ואת $\overrightarrow{QN}$, והסיקו שהמרובע $MPNQ$ הוא מקבילית.
2. הביעו בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ את $\overrightarrow{MN}$ ואת $\overrightarrow{PQ}$.
3. תהי $G$ אמצע הקטע $MN$. הביעו את $\overrightarrow{AG}$ בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$, והוכיחו ש-$G$ היא גם אמצע הקטע $PQ$.

---

## פתרונות מפורטים

הפתרונות לתרגילי הבגרות נכתבו עבור הקורס. הם אינם פתרונות רשמיים של משרד החינוך.

### פתרון א1

1. $3\underline{p}-2\underline{q}=3(2\underline{u}-\underline{v})-2(\underline{u}+3\underline{v})=6\underline{u}-3\underline{v}-2\underline{u}-6\underline{v}=4\underline{u}-9\underline{v}$.
2. $\underline{p}+\underline{q}=3\underline{u}+2\underline{v}$.
3. זו מערכת של שתי משוואות, כמו באלגברה. כדי להיפטר מ-$\underline{v}$ כופלים את $\underline{p}$ ב-$3$ ומחברים את $\underline{q}$:
   $$3\underline{p}+\underline{q}=6\underline{u}-3\underline{v}+\underline{u}+3\underline{v}=7\underline{u}\ \Rightarrow\ \underline{u}=\frac{3}{7}\underline{p}+\frac{1}{7}\underline{q}.$$
   כדי להיפטר מ-$\underline{u}$ כופלים את $\underline{q}$ ב-$2$ ומחסרים את $\underline{p}$:
   $$2\underline{q}-\underline{p}=2\underline{u}+6\underline{v}-2\underline{u}+\underline{v}=7\underline{v}\ \Rightarrow\ \underline{v}=-\frac{1}{7}\underline{p}+\frac{2}{7}\underline{q}.$$

### פתרון א2

כל הנקודות על הישר $AB$, ולכן כל הווקטורים הם כפולות של $\underline{u}$. נרשום את המקום של כל נקודה כווקטור מ-$A$:
$\overrightarrow{AM}=\frac{1}{2}\underline{u}$, $\overrightarrow{AP}=\frac{1}{4}\underline{u}$, $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AQ}=\overrightarrow{AB}+\overrightarrow{BQ}=\underline{u}+\underline{u}=2\underline{u}$.

עכשיו "סוף פחות התחלה":

- $\overrightarrow{AM}=\frac{1}{2}\underline{u}$, $\overrightarrow{AQ}=2\underline{u}$.
- $\overrightarrow{PB}=\underline{u}-\frac{1}{4}\underline{u}=\frac{3}{4}\underline{u}$.
- $\overrightarrow{PM}=\frac{1}{2}\underline{u}-\frac{1}{4}\underline{u}=\frac{1}{4}\underline{u}$.
- $\overrightarrow{QM}=\frac{1}{2}\underline{u}-2\underline{u}=-\frac{3}{2}\underline{u}$.
- $\overrightarrow{QP}=\frac{1}{4}\underline{u}-2\underline{u}=-\frac{7}{4}\underline{u}$.

המקדמים השליליים מתאימים לציור: מ-$Q$ אל $M$ ואל $P$ הולכים נגד כיוון $\underline{u}$.

### פתרון א3

1. $\overrightarrow{PQ}$ הוא כפולה של $\overrightarrow{AB}$ במקדם שאינו $0$, ולכן הישר $PQ$ מקביל לישר $AB$ או מתלכד איתו. נתון ש-$P$ אינה על הישר $AB$, ולכן $PQ\parallel AB$. האורך: $|-3|\cdot 4=12$. המקדם שלילי, ולכן הכיוונים הפוכים.
2. $\overrightarrow{AR}$ יוצא מ-$A$ והוא כפולה של $\overrightarrow{AB}$, ולכן $R$ על הישר $AB$. המקדם $\frac{1}{2}$: $R$ היא אמצע הקטע $AB$, ו-$AR=\frac{1}{2}\cdot 4=2$.

### פתרון א4

במקבילית $\overrightarrow{DC}=\underline{u}$ ו-$\overrightarrow{BC}=\underline{v}$.

- $\overrightarrow{AM}=\overrightarrow{AD}+\overrightarrow{DM}=\underline{v}+\frac{1}{2}\underline{u}=\frac{1}{2}\underline{u}+\underline{v}$.
- $\overrightarrow{AN}=\overrightarrow{AB}+\overrightarrow{BN}=\underline{u}+\frac{1}{3}\underline{v}$.
- $\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=\underline{u}+\frac{1}{3}\underline{v}-\frac{1}{2}\underline{u}-\underline{v}=\frac{1}{2}\underline{u}-\frac{2}{3}\underline{v}$.

בדיקה במסלול אחר: $\overrightarrow{MN}=\overrightarrow{MC}+\overrightarrow{CN}=\frac{1}{2}\underline{u}-\frac{2}{3}\underline{v}$ (כי $\overrightarrow{CN}=-\frac{2}{3}\overrightarrow{BC}$). אותה תשובה.

### פתרון א5 (קיץ תשפ"ה 2025, מועד א', שאלה 2 סעיף א)

$M$ אמצע $BD$. לפי נוסחת האמצע (או במסלול $A\to B\to M$):

$$\overrightarrow{AM}=\frac{1}{2}\overrightarrow{AB}+\frac{1}{2}\overrightarrow{AD}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}.$$

הולכים מ-$S$ דרך $A$:

$$\overrightarrow{SM}=\overrightarrow{SA}+\overrightarrow{AM}=-\underline{w}+\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}-\underline{w}.$$

הערה: בסעיף הזה לא השתמשנו בנתון ש-$SA$ גובה. הנתון הזה נדרש בסעיפים הבאים של השאלה.

### פתרון ב1

$\overrightarrow{DE}=\overrightarrow{AE}-\overrightarrow{AD}=\frac{2}{3}\underline{v}-\frac{2}{3}\underline{u}=\frac{2}{3}(\underline{v}-\underline{u})=\frac{2}{3}\overrightarrow{BC}$.

$\overrightarrow{DE}$ הוא כפולה של $\overrightarrow{BC}$ במקדם שאינו $0$, ולכן הישר $DE$ מקביל ל-$BC$ או מתלכד איתו. הנקודה $D$ נמצאת על הצלע $AB$ ואינה $B$ (כי $\overrightarrow{AD}=\frac{2}{3}\overrightarrow{AB}$), ולכן אינה על הישר $BC$. מכאן $DE\parallel BC$, ו-$DE:BC=2:3$.

### פתרון ב2

1. $\overrightarrow{BP}=\overrightarrow{AP}-\overrightarrow{AB}=2\underline{u}-\underline{v}-\underline{u}=\underline{u}-\underline{v}$.
2. $\overrightarrow{BC}=\underline{v}-\underline{u}$, ולכן $\overrightarrow{BP}=-(\underline{v}-\underline{u})=-1\cdot\overrightarrow{BC}$. שני הווקטורים יוצאים מ-$B$ ואחד כפולה של השני, ולכן $P$ על הישר $BC$ (כלי 2). המקדם $-1$: הנקודה $P$ נמצאת על המשך הצלע $CB$ מעבר ל-$B$, במרחק $BP=BC$. כלומר $B$ היא אמצע הקטע $PC$.

### פתרון ב3 (קיץ תשפ"ד 2024, מועד ב', שאלה 2 סעיף א)

כל הווקטורים הנתונים יוצאים מ-$S$, ולכן "סוף פחות התחלה" עם הנקודה $S$:

- $\overrightarrow{BF}=\overrightarrow{SF}-\overrightarrow{SB}=\underline{v}-\underline{w}$.
- $F$ אמצע $BC$, ולכן $\overrightarrow{BC}=2\overrightarrow{BF}$:
  $$\overrightarrow{BC}=2\underline{v}-2\underline{w}.$$
- $\overrightarrow{EF}=\overrightarrow{SF}-\overrightarrow{SE}=\underline{v}-\underline{u}$.
- אלכסוני ריבוע חוצים זה את זה, ולכן $E$ אמצע $BD$ ו-$\overrightarrow{DB}=2\overrightarrow{EB}$. מכאן
  $$\overrightarrow{DC}=\overrightarrow{DB}+\overrightarrow{BC}=2\overrightarrow{EB}+2\overrightarrow{BF}=2(\overrightarrow{EB}+\overrightarrow{BF})=2\overrightarrow{EF}=2\underline{v}-2\underline{u}.$$

דרך אחרת ל-$\overrightarrow{DC}$: $EF$ הוא קטע אמצעים במשולש $BDC$, ולכן $\overrightarrow{EF}=\frac{1}{2}\overrightarrow{DC}$ (דוגמה 2).

הערה: השתמשנו רק בכך שאלכסוני הבסיס חוצים זה את זה. זה נכון בכל מקבילית, לא רק בריבוע.

### פתרון ב4

1. $\overrightarrow{BC}=\underline{v}-\underline{u}$, $\overrightarrow{BD}=\underline{w}-\underline{u}$, ו-
   $$\overrightarrow{BP}=\overrightarrow{AP}-\overrightarrow{AB}=\frac{1}{6}\underline{u}+\frac{1}{3}\underline{v}+\frac{1}{2}\underline{w}-\underline{u}=-\frac{5}{6}\underline{u}+\frac{1}{3}\underline{v}+\frac{1}{2}\underline{w}.$$
2. מחשבים את אגף ימין:
   $$\frac{1}{3}\overrightarrow{BC}+\frac{1}{2}\overrightarrow{BD}=\frac{1}{3}\underline{v}-\frac{1}{3}\underline{u}+\frac{1}{2}\underline{w}-\frac{1}{2}\underline{u}=-\frac{5}{6}\underline{u}+\frac{1}{3}\underline{v}+\frac{1}{2}\underline{w}.$$
   זה בדיוק $\overrightarrow{BP}$. הנקודות $B$, $C$, $D$ אינן על ישר אחד (הן קודקודים של פאה), והווקטור $\overrightarrow{BP}$ יוצא מ-$B$ והוא צירוף לינארי של $\overrightarrow{BC}$ ו-$\overrightarrow{BD}$. לפי כלי 4, $P$ במישור $BCD$.

   איך מנחשים את המקדמים $\frac{1}{3}$ ו-$\frac{1}{2}$? רק $\overrightarrow{BC}$ מכיל את $\underline{v}$, ולכן המקדם שלו חייב להיות המקדם של $\underline{v}$ ב-$\overrightarrow{BP}$, כלומר $\frac{1}{3}$. רק $\overrightarrow{BD}$ מכיל את $\underline{w}$, ולכן המקדם שלו $\frac{1}{2}$. אחר כך בודקים שגם המקדם של $\underline{u}$ מסתדר: $-\frac{1}{3}-\frac{1}{2}=-\frac{5}{6}$. מסתדר.

### פתרון ב5

1. בשעתיים הראשונות מהירות הסירה ביחס לקרקע היא $\underline{b}+\underline{c}$, וההעתק הוא $2(\underline{b}+\underline{c})$. בשעה האחרונה המהירות היא $\underline{c}$, וההעתק $1\cdot\underline{c}$. בסך הכול:
   $$2(\underline{b}+\underline{c})+\underline{c}=2\underline{b}+3\underline{c}.$$
   הגיוני: המנוע פעל שעתיים, והזרם פעל שלוש שעות.
2. $2\underline{b}$ הוא $20$ ק"מ צפונה, ו-$3\underline{c}$ הוא $15$ ק"מ מזרחה. הם מאונכים:
   $$|2\underline{b}+3\underline{c}|=\sqrt{20^2+15^2}=\sqrt{625}=25 \text{ ק"מ}.$$
   הכיוון: זווית $\alpha$ מזרחה מהצפון, עם $\tan\alpha=\frac{15}{20}$, כלומר $\alpha\approx 36.87^\circ$.

### פתרון ג1 (קיץ תשפ"ו 2026, מועד ב', שאלה 2 סעיף א)

כל הווקטורים הנתונים יוצאים מ-$A$. מביעים קודם את שני המקצועות שעליהם נמצאות הנקודות:

- $\overrightarrow{SD}=\overrightarrow{AD}-\overrightarrow{AS}=\underline{u}-\underline{w}$.
- $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=\underline{v}+\underline{u}$ (בריבוע $\overrightarrow{BC}=\overrightarrow{AD}$), ולכן $\overrightarrow{SC}=\overrightarrow{AC}-\overrightarrow{AS}=\underline{u}+\underline{v}-\underline{w}$.

$E$ על המקצוע $SD$ ו-$SE=\frac{3}{4}\cdot SD$, ולכן $\overrightarrow{SE}=\frac{3}{4}\overrightarrow{SD}=\frac{3}{4}\underline{u}-\frac{3}{4}\underline{w}$.
ונתון $\overrightarrow{SN}=k\cdot\overrightarrow{SC}=k\underline{u}+k\underline{v}-k\underline{w}$.

שני הווקטורים יוצאים מ-$S$, ולכן:

$$\overrightarrow{EN}=\overrightarrow{SN}-\overrightarrow{SE}=k\underline{u}+k\underline{v}-k\underline{w}-\frac{3}{4}\underline{u}+\frac{3}{4}\underline{w}=\left(k-\frac{3}{4}\right)\underline{u}+k\underline{v}+\left(\frac{3}{4}-k\right)\underline{w}.$$

הערה: בסעיף הזה לא השתמשנו בנתון ש-$AS$ גובה ובנתון על אורכו. הם נדרשים בסעיפים הבאים של השאלה.

### פתרון ג2 (קיץ תשפ"ה 2025, מועד ב', שאלה 2 סעיף א)

**(1)** שלב אחרי שלב, לפי סדר הגדרת הנקודות.

- $\overrightarrow{O'B}=\overrightarrow{OB}-\overrightarrow{OO'}=\underline{v}-\underline{w}$, ולכן $\overrightarrow{O'E}=\frac{1}{3}\underline{v}-\frac{1}{3}\underline{w}$.
- $\overrightarrow{AE}=\overrightarrow{AO}+\overrightarrow{OO'}+\overrightarrow{O'E}=-\underline{u}+\underline{w}+\frac{1}{3}\underline{v}-\frac{1}{3}\underline{w}=-\underline{u}+\frac{1}{3}\underline{v}+\frac{2}{3}\underline{w}$.
- $\overrightarrow{AN}=\frac{3}{4}\overrightarrow{AE}=-\frac{3}{4}\underline{u}+\frac{1}{4}\underline{v}+\frac{1}{2}\underline{w}$.
- $\overrightarrow{O'N}=\overrightarrow{O'O}+\overrightarrow{OA}+\overrightarrow{AN}=-\underline{w}+\underline{u}-\frac{3}{4}\underline{u}+\frac{1}{4}\underline{v}+\frac{1}{2}\underline{w}$, כלומר

$$\overrightarrow{O'N}=\frac{1}{4}\underline{u}+\frac{1}{4}\underline{v}-\frac{1}{2}\underline{w}.$$

**(2)** מביעים את $\overrightarrow{O'K}$. $K$ אמצע $AB$, ולכן לפי נוסחת האמצע $\overrightarrow{OK}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}$, ו-

$$\overrightarrow{O'K}=\overrightarrow{O'O}+\overrightarrow{OK}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}-\underline{w}.$$

משווים ל-$\overrightarrow{O'N}$: $2\cdot\overrightarrow{O'N}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}-\underline{w}$. כלומר

$$\overrightarrow{O'K}=2\cdot\overrightarrow{O'N}.$$

שני הווקטורים יוצאים מאותה נקודה $O'$, ואחד מהם כפולה של השני. לכן הנקודות $O'$, $N$, $K$ נמצאות על ישר אחד (כלי 2).

מהשוויון גם $|\overrightarrow{O'K}|=2\cdot|\overrightarrow{O'N}|$, ולכן היחס בין $O'K$ ובין $O'N$ הוא $2:1$. (הנקודה $N$ היא אמצע הקטע $O'K$.)

הערה: בסעיף הזה לא השתמשנו בנתון שהמנסרה ישרה ובנתון על הזווית. הם נדרשים בסעיפים הבאים של השאלה.

### פתרון ג3

נרשום את המקום של כל נקודה כווקטור מ-$A$. לפי נוסחת האמצע:

$$\overrightarrow{AM}=\frac{1}{2}\underline{u},\quad\overrightarrow{AP}=\frac{1}{2}\underline{v},\quad\overrightarrow{AN}=\frac{1}{2}\underline{v}+\frac{1}{2}\underline{w},\quad\overrightarrow{AQ}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{w}.$$

1. $\overrightarrow{MP}=\overrightarrow{AP}-\overrightarrow{AM}=\frac{1}{2}\underline{v}-\frac{1}{2}\underline{u}$.
   $\overrightarrow{QN}=\overrightarrow{AN}-\overrightarrow{AQ}=\frac{1}{2}\underline{v}+\frac{1}{2}\underline{w}-\frac{1}{2}\underline{u}-\frac{1}{2}\underline{w}=\frac{1}{2}\underline{v}-\frac{1}{2}\underline{u}$.
   לכן $\overrightarrow{MP}=\overrightarrow{QN}$. הנקודות $M$, $P$, $N$, $Q$ אינן על ישר אחד (ראו ההערה בסוף הפתרון), ולפי מבחן המקבילית משיעור 01 המרובע $MPNQ$ הוא מקבילית.
   (שני הווקטורים שווים ל-$\frac{1}{2}\overrightarrow{BC}$: אלה קטעי אמצעים במשולשים $ABC$ ו-$DBC$.)
2. $\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=-\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}+\frac{1}{2}\underline{w}$.
   $\overrightarrow{PQ}=\overrightarrow{AQ}-\overrightarrow{AP}=\frac{1}{2}\underline{u}-\frac{1}{2}\underline{v}+\frac{1}{2}\underline{w}$.
3. $G$ אמצע $MN$, ולכן לפי נוסחת האמצע
   $$\overrightarrow{AG}=\frac{1}{2}\overrightarrow{AM}+\frac{1}{2}\overrightarrow{AN}=\frac{1}{4}\underline{u}+\frac{1}{4}\underline{v}+\frac{1}{4}\underline{w}.$$
   תהי $G'$ אמצע $PQ$. באותו אופן
   $$\overrightarrow{AG'}=\frac{1}{2}\overrightarrow{AP}+\frac{1}{2}\overrightarrow{AQ}=\frac{1}{4}\underline{v}+\frac{1}{4}\underline{u}+\frac{1}{4}\underline{w}.$$
   קיבלנו $\overrightarrow{AG}=\overrightarrow{AG'}$. שני וקטורים שווים שיוצאים מאותה נקודה מסתיימים באותה נקודה, ולכן $G'=G$: הנקודה $G$ היא גם אמצע $PQ$.

   זה מתאים לסעיף 1: $MN$ ו-$PQ$ הם האלכסונים של המקבילית $MPNQ$, ואלכסוני מקבילית חוצים זה את זה.

הערה לסעיף 1: למה ארבע הנקודות אינן על ישר אחד? אילו היו, הישר הזה היה עובר דרך $M$ ו-$P$, והווקטור $\overrightarrow{MN}$ היה כפולה של $\overrightarrow{MP}$. אבל $\overrightarrow{MP}$ מקביל למישור $ABC$ (הוא צירוף של $\underline{u}$ ו-$\underline{v}$), ו-$\overrightarrow{MN}=\overrightarrow{MP}+\frac{1}{2}\underline{w}$ אינו מקביל למישור הזה, כי $\underline{w}=\overrightarrow{AD}$ יוצא מהמישור. הנימוק המלא לטענה האחרונה נשען על שיעור 03.

---

## טעויות נפוצות

1. **כפולה בלי נקודה משותפת.** $\overrightarrow{PQ}=t\cdot\overrightarrow{AB}$ מוכיח הקבלה (או התלכדות). כדי להוכיח ששלוש נקודות על ישר אחד צריך שני וקטורים שיוצאים מ**אותה** נקודה, למשל $\overrightarrow{PR}=t\cdot\overrightarrow{PQ}$.
2. **בדיקת מקדם אחד בלבד.** כדי ש-$\overrightarrow{DP}=t\cdot\overrightarrow{DM}$, אותו $t$ צריך להתאים למקדם של **כל** וקטור. מוצאים $t$ ממקדם אחד ובודקים באחרים.
3. **בלבול בין יחס למקדם.** $BD:DC=1:2$ נותן $\overrightarrow{BD}=\frac{1}{3}\overrightarrow{BC}$, לא $\frac{1}{2}\overrightarrow{BC}$. המכנה הוא סכום החלקים.
4. **מאיזה קצה מודדים.** $\overrightarrow{SE}=\frac{3}{4}\overrightarrow{SD}$ מודד מ-$S$. אז $\overrightarrow{ED}=\frac{1}{4}\overrightarrow{SD}$ ו-$\overrightarrow{DE}=-\frac{1}{4}\overrightarrow{SD}$.
5. **סימון שונה משאלה לשאלה.** בשאלה אחת $\underline{u}=\overrightarrow{AB}$, ובאחרת $\underline{u}=\overrightarrow{AD}$ או $\underline{u}=\overrightarrow{SE}$. קוראים את הסימון לפני שמתחילים, ורושמים אותו על הסרטוט.
6. **וקטורים שיוצאים מקודקוד אחר.** כשכל הנתונים יוצאים מ-$S$ (כמו בתרגיל ב3), הכלי הוא "סוף פחות התחלה": $\overrightarrow{BF}=\overrightarrow{SF}-\overrightarrow{SB}$.
7. **יחס אורכים עם סימן.** אם $\overrightarrow{BP}=-\overrightarrow{BC}$, יחס האורכים הוא $1:1$. הסימן אומר רק לאיזה צד.
8. **"כפולה, ולכן מקבילים" כשהישרים מתלכדים.** אם $\overrightarrow{PQ}=t\cdot\overrightarrow{AB}$ ו-$P$ על הישר $AB$, הישרים מתלכדים. לפני שכותבים "מקבילים" מוודאים שיש נקודה שאינה משותפת.
9. **פרמטר שנעלם.** כשכופלים $k$ בסוגריים, $k$ נכנס לכל איבר: $k(\underline{u}+\underline{v}-\underline{w})=k\underline{u}+k\underline{v}-k\underline{w}$.

---

## מבדק הבנה

**1.** מהו צירוף לינארי של $\underline{u}$ ו-$\underline{v}$? האם $\underline{u}$ עצמו הוא צירוף כזה?

<details>
<summary>תשובה</summary>

כל וקטור מהצורה $s\underline{u}+t\underline{v}$, כאשר $s$, $t$ מספרים ממשיים. כן: $\underline{u}=1\cdot\underline{u}+0\cdot\underline{v}$.

</details>

**2.** נתון $\overrightarrow{PQ}=-2\cdot\overrightarrow{AB}$, והנקודה $P$ אינה על הישר $AB$. מה אפשר להסיק?

<details>
<summary>תשובה</summary>

$PQ\parallel AB$, אורך $PQ$ הוא פי $2$ מאורך $AB$, והווקטורים בכיוונים הפוכים.

</details>

**3.** $M$ היא אמצע הצלע $BC$ במשולש $ABC$. כתבו את $\overrightarrow{AM}$ כצירוף לינארי של $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$.

<details>
<summary>תשובה</summary>

$\overrightarrow{AM}=\frac{1}{2}\overrightarrow{AB}+\frac{1}{2}\overrightarrow{AC}$.

</details>

**4.** במשולש $ABC$ הנקודה $P$ מקיימת $\overrightarrow{AP}=3\overrightarrow{AB}-2\overrightarrow{AC}$. האם $P$ על הישר $BC$?

<details>
<summary>תשובה</summary>

כן. $\overrightarrow{BP}=\overrightarrow{AP}-\overrightarrow{AB}=2\overrightarrow{AB}-2\overrightarrow{AC}=-2(\overrightarrow{AC}-\overrightarrow{AB})=-2\overrightarrow{BC}$. שני הווקטורים יוצאים מ-$B$, ולכן $P$ על הישר $BC$ (מעבר ל-$B$, במרחק $2\cdot BC$ ממנה).

</details>

**5.** פשטו: $3(\underline{u}+2\underline{v})-2(\underline{u}-\underline{v})$.

<details>
<summary>תשובה</summary>

$3\underline{u}+6\underline{v}-2\underline{u}+2\underline{v}=\underline{u}+8\underline{v}$.

</details>

**6.** $A$, $B$, $C$ אינן על ישר אחד, ו-$\overrightarrow{AP}=2\overrightarrow{AB}-5\overrightarrow{AC}$. האם $P$ במישור $ABC$? ומה אפשר לומר על וקטור $\underline{q}=2\overrightarrow{AB}-5\overrightarrow{AC}$ שמצויר מנקודה שמחוץ למישור?

<details>
<summary>תשובה</summary>

$P$ במישור $ABC$: הווקטור $\overrightarrow{AP}$ יוצא מ-$A$ והוא צירוף לינארי של $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$. הווקטור $\underline{q}$ הוא אותו וקטור, וכשמציירים אותו מנקודה שמחוץ למישור הוא נמצא במישור מקביל למישור $ABC$.

</details>

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"ב – חמש יח"ל", משרד החינוך. פרק הווקטורים, סעיפים 4, 6 ו-7, עמ' 4 (המספר המודפס בתחתית העמוד). "משפט הישר" ו"משפט המישור" הם סעיפים 6 ו-7 שם. השמות, ההסברים והחלוקה ל"כלים" הם של הקורס.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיפים 1.2.1, 1.2.3, 1.2.4 ושורת שיעור 02 בסעיף ג'; רשימת השאלונים והכתובות בסעיף ה'.
- **שאלוני בגרות שצוטטו** (שאלון 035572, אתר משרד החינוך). בכל שאלה הובאו רק הסעיפים שמתאימים לשיעור:
  - קיץ תשפ"ו (2026), מועד א', שאלה 2 סעיפים א–ב (דוגמה 5): `https://meyda.education.gov.il/sheeloney_bagrut/2026/6/HEB/35572.pdf`
  - קיץ תשפ"ה (2025), מועד א', שאלה 2 סעיף א (תרגיל א5): `https://meyda.education.gov.il/sheeloney_bagrut/2025/6/HEB/35572.pdf`
  - קיץ תשפ"ד (2024), מועד ב', שאלה 2 סעיף א (תרגיל ב3): `https://meyda.education.gov.il/sheeloney_bagrut/2024/8/HEB/35572.pdf`
  - קיץ תשפ"ו (2026), מועד ב', שאלה 2 סעיף א (תרגיל ג1): `https://meyda.education.gov.il/sheeloney_bagrut/2026/8/HEB/35572.pdf`
  - קיץ תשפ"ה (2025), מועד ב', שאלה 2 סעיף א (תרגיל ג2): `https://meyda.education.gov.il/sheeloney_bagrut/2025/8/HEB/35572.pdf`
- **על הציטוט:** נוסח השאלות הועתק מקובצי השאלונים. הסרטוטים אינם מובאים, ובמקומם יש תיאור במילים (מסומן "בסרטוט:"). סימון הווקטורים הותאם לסימון של הקורס ($\overrightarrow{AB}$, $\underline{u}$), שהוא גם הסימון שבשאלונים.
- **תרגיל ג3** הוא מקורי. הוא ברוח דוגמה 13 בנספח 2 לתוכנית (עמ' 21), שעוסקת בקטעים המחברים אמצעי מקצועות נגדיים בטטראדר, אבל אינו העתק שלה.
- **פתרונות:** כל הפתרונות נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/02-linear-combination.py`). לא נמצאו פתרונות רשמיים לשאלונים (ראו מפת הקורס), ולכן הפתרונות לתרגילי הבגרות אינם פתרונות רשמיים.

**הערות ⚠ על התוכנית**

- ⚠ סעיפים 6 ו-7 בתוכנית מדברים על וקטור ש"נמצא על הישר" או "במישור". וקטור אינו קשור למקום, ולכן הניסוח דורש פירוש. בשיעור פירשנו: אפשר לצייר את הווקטור כך שזנבו וראשו על הישר (או במישור). זה פירוש של הקורס, שמתיישב עם המילים "או על ישרים מקבילים לו" ו"או במישור מקביל לו" שבתוכנית.
- ⚠ סעיף 6 בתוכנית מנוסח "לכל סקלר $a$ (שאינו $0$), וקטור הוא מהצורה $a\cdot\overrightarrow{AB}$ אם ורק אם...". קריאה מילולית ("לכל $a$") אינה נכונה, כי וקטור על הישר מתאים לסקלר אחד בלבד. בשיעור ניסחנו את שני הכיוונים בנפרד, עם "קיים סקלר $a\neq 0$".
- ⚠ סעיף 4 בתוכנית מזכיר שימוש בצירופים לינאריים ב"בעיות פיזיקליות" בלי לפרט אילו. בשיעור הובאו בעיות העתק ומהירות בלבד (דוגמה 6, תרגיל ב5). זו בחירה של הקורס.
