# שיעור 06: ניצבות במרחב: הוכחות במכפלה סקלרית

| | |
|---|---|
| **מספר השיעור** | 06 (`06-dot-product-proofs`) |
| **נושא** | וקטורים, פרק "מכפלה סקלרית": שימוש בווקטורים להוכחת משפטים |
| **סעיפי התוכנית** | סעיף 13 בפרק הווקטורים: עמ' 5 בתוכנית, ודגש 4 בעמ' 5–6; דוגמה 16 בנספח 2, עמ' 22. במפת הקורס: 1.3.3 |
| **ידע מקדים** | שיעור 05 ([`05-dot-product.md`](05-dot-product.md)), שיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)) |
| **זמן משוער** | כ-120 דקות: כ-45 דקות קריאה ודוגמאות, כ-75 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

---

## מטרות

בסוף השיעור תדעו:

1. להשתמש בכך ששני וקטורים שונים מאפס מאונכים זה לזה אם ורק אם המכפלה הסקלרית שלהם היא $0$, כדי להוכיח ניצבות של ישרים.
2. להוכיח בעזרת וקטורים שישר ניצב למישור אם ורק אם הוא מאונך לשני ישרים לא מקבילים במישור.
3. להוכיח בעזרת וקטורים שישר במישור מאונך למשופע אם ורק אם הוא מאונך להיטל של המשופע על המישור.
4. לבנות הוכחה וקטורית בגוף: לבחור שלושה וקטורים כבסיס, להביע בהם את הווקטורים הדרושים, ולחשב מכפלות סקלריות מתוך הנתונים.
5. להוכיח בעזרת מכפלה סקלרית משפטים מוכרים בגאומטריה של המישור, כמו התיכון ליתר במשולש ישר זווית ופגישת הגבהים.

---

## ידע מקדים

משיעור 05 ([`05-dot-product.md`](05-dot-product.md)) נשתמש בכל אלה:

- ההגדרה $\underline{u}\cdot\underline{v}=|\underline{u}|\cdot|\underline{v}|\cdot\cos\alpha$, כאשר $\alpha$ הזווית בין הווקטורים.
- שני וקטורים שונים מאפס מאונכים זה לזה אם ורק אם $\underline{u}\cdot\underline{v}=0$.
- $\underline{u}\cdot\underline{u}=|\underline{u}|^2$.
- חוקי המכפלה: $\underline{u}\cdot\underline{v}=\underline{v}\cdot\underline{u}$, ופתיחת סוגריים: $(s\underline{u}+t\underline{v})\cdot\underline{w}=s(\underline{u}\cdot\underline{w})+t(\underline{v}\cdot\underline{w})$.

משיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)) נשתמש ב**משפט המישור**: אם $\underline{a}$ ו-$\underline{b}$ אינם מקבילים ומונחים במישור, כל וקטור של המישור הוא צירוף לינארי $s\underline{a}+t\underline{b}$.

משיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)): סימון $\overrightarrow{AB}$, כלל המשולש, "סוף פחות התחלה".

---

## הסבר מלא

### 1. מה מוכיחים כאן

בשיעור 05 למדנו לחשב מכפלה סקלרית. בשיעור הזה משתמשים בה כדי **להוכיח**. כמעט כל הוכחה כאן בנויה על אותו רעיון:

> במקום לצייר זוויות ולחפש משולשים דומים, מביעים את הווקטורים שבשאלה בעזרת שלושה וקטורים נתונים, ומחשבים מכפלה סקלרית. אם יוצא $0$, יש ניצבות.

התוכנית (סעיף 13, עמ' 5) מבקשת "שימוש בווקטורים להוכחת המשפטים", ומביאה שני משפטים כדוגמה: ישר ניצב למישור, ומשפט המשופע וההיטל. היא מוסיפה "וגם הוכחה באמצעות וקטורים של משפטים נוספים שכבר הוכחו בעבר". בשיעור נוכיח את שני המשפטים, ובדוגמאות נוכיח גם משפטים מגאומטריית המישור.

### 2. ניצבות של ישרים כמכפלה סקלרית

**הגדרה (מוסכמה של הקורס).** שני ישרים מאונכים זה לזה אם וקטורי הכיוון שלהם מאונכים. זה נכון גם לישרים שאינם נחתכים: זוויות בין ישרים נמדדות לפי הכיוונים.

לכן, אם $\underline{a}$ ו-$\underline{b}$ הם וקטורי כיוון שונים מאפס של שני ישרים:

$$\text{הישרים מאונכים}\iff\underline{a}\cdot\underline{b}=0.$$

זה **כלי 1**. כל ההוכחות בשיעור מסתיימות בו: מראים שמכפלה סקלרית מסוימת היא $0$.

שני טריקים שחוזרים הרבה. שניהם נובעים מפתיחת סוגריים:

$$|\underline{u}+\underline{v}|^2=|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2,\qquad |\underline{u}-\underline{v}|^2=|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2.$$

- **טריק א.** מחסירים: $|\underline{u}+\underline{v}|^2-|\underline{u}-\underline{v}|^2=4\,\underline{u}\cdot\underline{v}$. לכן $|\underline{u}+\underline{v}|=|\underline{u}-\underline{v}|$ אם ורק אם $\underline{u}\cdot\underline{v}=0$. (בצורה גאומטרית: אלכסוני מקבילית שווים אם ורק אם היא מלבן.)
- **טריק ב.** $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=|\underline{u}|^2-|\underline{v}|^2$. לכן $\underline{u}+\underline{v}\perp\underline{u}-\underline{v}$ אם ורק אם $|\underline{u}|=|\underline{v}|$. (אלכסוני מקבילית מאונכים אם ורק אם היא מעוין.)

### 3. משפט: ישר ניצב למישור

**מה נתון ומה מוכיחים.** ישר $\ell$ ניצב למישור $\pi$ אם הוא מאונך לכל ישר במישור. כדי להוכיח זאת, אין צורך לבדוק אינסוף ישרים:

**משפט 1.** ישר ניצב למישור אם ורק אם הוא מאונך לשני ישרים לא מקבילים במישור.

**הוכחה.** יהי $\underline{w}$ וקטור כיוון של $\ell$. יהיו $\underline{a}$ ו-$\underline{b}$ וקטורי כיוון של שני ישרים לא מקבילים במישור $\pi$.

*כיוון ראשון.* אם $\ell\perp\pi$, הישר מאונך לכל ישר במישור, ובפרט לשניים האלה. זה נכון לפי ההגדרה.

*כיוון שני.* נתון $\underline{w}\cdot\underline{a}=0$ ו-$\underline{w}\cdot\underline{b}=0$. יהי ישר כלשהו במישור, עם וקטור כיוון $\underline{x}$. כי $\underline{a}$ ו-$\underline{b}$ אינם מקבילים וממוקמים במישור, לפי משפט המישור (שיעור 02) קיימים מספרים $s,t$ כך ש-

$$\underline{x}=s\underline{a}+t\underline{b}.$$

עכשיו פותחים סוגריים:

$$\underline{w}\cdot\underline{x}=s\,(\underline{w}\cdot\underline{a})+t\,(\underline{w}\cdot\underline{b})=s\cdot0+t\cdot0=0.$$

כלומר $\ell$ מאונך לכל ישר במישור, ולכן $\ell\perp\pi$. $\blacksquare$

שימו לב לשני דברים:

- ההוכחה משתמשת רק בכיוונים. לכן לא משנה אם הישר $\ell$ חותך את שני הישרים, עובר דרך נקודה אחרת, או מוטל מחוץ למישור. התוכנית (דגש 4, עמ' 5–6) מנסחת את המשפט כך: ישר מאונך למישור אם ורק אם הוא מאונך לשני ישרים שונים שעוברים דרך עקבו. זה מקרה פרטי של משפט 1, וההוכחה שלמעלה מכסה אותו.
- התנאי "לא מקבילים" הכרחי. אם $\underline{a}$ ו-$\underline{b}$ מקבילים, כל צירוף שלהם נשאר על ישר אחד, והם לא מייצרים את כל המישור.

**כלי 2.** כדי להוכיח ש-$\ell\perp\pi$: בוחרים שני וקטורים לא מקבילים $\underline{a},\underline{b}$ במישור, ומראים $\underline{w}\cdot\underline{a}=0$ ו-$\underline{w}\cdot\underline{b}=0$.

**דוגמה קצרה.** בקובייה $ABCDA'B'C'D'$ נסמן $\underline{a}=\overrightarrow{AB}$, $\underline{b}=\overrightarrow{AD}$ (אינם מקבילים, ושניהם במישור הבסיס $ABCD$) ו-$\underline{w}=\overrightarrow{AA'}$. המקצוע $AA'$ מאונך ל-$AB$ ול-$AD$, כלומר $\underline{w}\cdot\underline{a}=0$ ו-$\underline{w}\cdot\underline{b}=0$. לכן $\underline{w}$ מאונך גם ל-$3\underline{a}-2\underline{b}$: $\underline{w}\cdot(3\underline{a}-2\underline{b})=3\cdot0-2\cdot0=0$. כך גם לכל וקטור אחר של מישור הבסיס, למשל לאלכסון $\overrightarrow{AC}=\underline{a}+\underline{b}$.

**כלי 3.** בכיוון ההפוך: אם נתון $\ell\perp\pi$, אז $\underline{w}\cdot\underline{x}=0$ לכל וקטור $\underline{x}$ במישור. אפשר לבחור את שני הווקטורים הנוחים ביותר ולהשתמש בהם כמשוואות.

### 4. משפט המשופע וההיטל

**הגדרות.** ישר $m$ שחותך את המישור $\pi$ בנקודה $P$ ואינו ניצב לו נקרא **משופע** (למישור). נבחר נקודה $X\neq P$ על $m$, ונוריד ממנה אנך למישור. רגל האנך היא $X'$. הישר $PX'$ הוא **ההיטל** של $m$ על המישור.

**משפט 2 (משפט המשופע וההיטל).** ישר במישור מאונך למשופע אם ורק אם הוא מאונך להיטל של המשופע על המישור.

**הוכחה.** נסמן $\underline{p}=\overrightarrow{PX'}$ (וקטור על ההיטל, שנמצא במישור) ו-$\underline{n}=\overrightarrow{X'X}$ (האנך למישור). לפי כלל המשולש:

$$\overrightarrow{PX}=\underline{p}+\underline{n}.$$

זה וקטור כיוון של המשופע. יהי $\underline{d}$ וקטור כיוון של ישר כלשהו במישור. כי $\underline{n}$ ניצב למישור, הוא מאונך לכל וקטור במישור, ולכן $\underline{d}\cdot\underline{n}=0$. נחשב:

$$\underline{d}\cdot\overrightarrow{PX}=\underline{d}\cdot\underline{p}+\underline{d}\cdot\underline{n}=\underline{d}\cdot\underline{p}+0=\underline{d}\cdot\underline{p}.$$

שני אגפי המשוואה מתאפסים יחד. כלומר הישר מאונך למשופע אם ורק אם הוא מאונך להיטל. $\blacksquare$

שימו לב: ההוכחה לא דרשה ש-$\underline{p}\neq\underline{0}$ בכל מקום, אבל בהגדרה $X'\neq P$, כי אחרת $m$ ניצב למישור ואינו משופע.

**כלי 4.** משפט המשופע וההיטל, בצורה מעשית: כדי להראות שישר במישור מאונך למשופע, בודקים את הניצבות להיטל, וההפך.

בתוכנית (סעיף 13, עמ' 5) המשפט מנוסח כך: "ישר במישור ניצב למשופע למישור אם ורק אם הוא מאונך להיטל המשופע על המישור". השם "משפט המשופע וההיטל" הוא שם של הקורס.

### 5. איך בונים הוכחה וקטורית בגוף

כמעט כל שאלת הוכחה בשאלון נראית כך: גוף (קובייה, תיבה, פירמידה) ושלושה וקטורים $\underline{u},\underline{v},\underline{w}$ שיוצאים מקודקוד אחד. הדרך:

1. **רושמים את הסימון.** מעתיקים אותו לסרטוט.
2. **כותבים מה ידוע על המכפלות.** מה אורכי $\underline{u},\underline{v},\underline{w}$, ואילו זוגות מאונכים. בקובייה ובתיבה שלושת הווקטורים מאונכים זה לזה, ובקובייה גם שווים באורכם. בפירמידה שגובהה $SA$, הווקטור $\overrightarrow{AS}$ מאונך לכל וקטור שבבסיס (משפט 1, כיוון ראשון).
3. **מביעים את הווקטורים שבשאלה** (שיעור 01–02).
4. **מחשבים את המכפלה הסקלרית.** פותחים סוגריים, ומוחקים כל מכפלה של זוג מאונך. נשארים עם $|\underline{u}|^2$ ודומיו.
5. **מסיקים.** אם יצא $0$, יש ניצבות. כדי לטעון ש-$\ell\perp\pi$ צריך שני וקטורים לא מקבילים במישור, וצריך לומר שהם אינם מקבילים.

**שלב 4 בטבלה.** כשהווקטורים $\underline{u},\underline{v},\underline{w}$ מאונכים זה לזה, המכפלה הסקלרית של שני צירופים היא

$$(a_1\underline{u}+a_2\underline{v}+a_3\underline{w})\cdot(b_1\underline{u}+b_2\underline{v}+b_3\underline{w})=a_1b_1|\underline{u}|^2+a_2b_2|\underline{v}|^2+a_3b_3|\underline{w}|^2.$$

כלומר מכפילים מקדמים באותו מקום, וכופלים בריבוע האורך. זה **כלי 5**. הוא נכון רק כשהווקטורים מאונכים זה לזה.

### 6. המשפטים שמותר להסתמך עליהם

בהוכחות כאן השתמשנו רק בהגדרות ובמשפטים 1 ו-2 שהוכחנו. התוכנית (סעיף 13) אומרת שאפשר להוכיח וקטורית גם משפטים "שכבר הוכחו בעבר", אבל אינה מפרטת אילו משפטי גאומטריה מותר לצטט בלי הוכחה (ראו ⚠ במקורות). הכלל שלנו: אם אפשר להוכיח את הטענה במכפלה סקלרית בכמה שורות, כותבים את ההוכחה.

### 7. איך כותבים הוכחה כזאת

הוכחה וקטורית טובה נראית כך. הדוגמה היא דוגמה 4, בקצרה.

| שלב | מה כותבים |
|---|---|
| נתונים על הווקטורים | "בקובייה $|\underline{u}|=|\underline{v}|=|\underline{w}|$ והם מאונכים זה לזה" |
| ביטויים | $\overrightarrow{CA'}=\underline{w}-\underline{u}-\underline{v}$, $\overrightarrow{BD}=\underline{v}-\underline{u}$, $\overrightarrow{BC'}=\underline{v}+\underline{w}$ |
| חישוב | $\overrightarrow{CA'}\cdot\overrightarrow{BD}=0$ ו-$\overrightarrow{CA'}\cdot\overrightarrow{BC'}=0$ |
| אי-הקבלה | "$\overrightarrow{BD}$ ו-$\overrightarrow{BC'}$ אינם מקבילים" |
| מסקנה | "לכן $CA'$ ניצב למישור $BC'D$" |

שני דברים שבודקים לפני ההגשה. האם כל מכפלה שמחקתי בגלל ניצבות באמת מכפלה של זוג מאונך מהנתונים? והאם מי שקורא רואה למה שני הווקטורים שבמישור אינם מקבילים?

---

## דוגמאות פתורות

### דוגמה 1 [מהתוכנית]: התיכון ליתר

**המשפט** (תוכנית הלימודים, נספח 2, דוגמה 16, סעיף 1, עמ' 22: "הוכחת משפטים בכלים וקטוריים"): במשולש ישר זווית אורך התיכון ליתר שווה למחצית אורך היתר.

**הוכחה.** במשולש $ABC$ הזווית $A$ ישרה, ו-$M$ אמצע היתר $BC$. נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$. כי $A$ ישרה, $\underline{u}\cdot\underline{v}=0$.

לפי נוסחת האמצע $\overrightarrow{AM}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}$, וגם $\overrightarrow{BC}=\underline{v}-\underline{u}$. נחשב ריבועי אורכים:

$$|\overrightarrow{AM}|^2=\frac{1}{4}\left(|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2\right)=\frac{1}{4}\left(|\underline{u}|^2+|\underline{v}|^2\right),$$

$$|\overrightarrow{BC}|^2=|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2=|\underline{u}|^2+|\underline{v}|^2.$$

לכן $|\overrightarrow{AM}|^2=\frac{1}{4}|\overrightarrow{BC}|^2$, כלומר $AM=\frac{1}{2}BC$. $\blacksquare$

(בדרך אגב קיבלנו גם את משפט פיתגורס: $|\overrightarrow{BC}|^2=|\underline{u}|^2+|\underline{v}|^2$.)

### דוגמה 2 [מהתוכנית]: שלושת הגבהים נפגשים

**המשפט** (נספח 2, דוגמה 16, סעיף 5, עמ' 22): כל הגבהים במשולש נפגשים בנקודה אחת.

**הוכחה.** במשולש $ABC$ הגבהים מ-$A$ ומ-$B$ אינם מקבילים (כי $BC$ ו-$CA$ אינם מקבילים), ולכן נחתכים בנקודה $H$. נסמן $\underline{a}=\overrightarrow{HA}$, $\underline{b}=\overrightarrow{HB}$, $\underline{c}=\overrightarrow{HC}$. כל הווקטורים יוצאים מ-$H$, ולכן $\overrightarrow{BC}=\underline{c}-\underline{b}$ וכן הלאה.

- $H$ על הגובה מ-$A$: $\underline{a}\cdot(\underline{c}-\underline{b})=0$.
- $H$ על הגובה מ-$B$: $\underline{b}\cdot(\underline{a}-\underline{c})=0$.

מחברים את שתי המשוואות:

$$\underline{a}\cdot\underline{c}-\underline{a}\cdot\underline{b}+\underline{b}\cdot\underline{a}-\underline{b}\cdot\underline{c}=\underline{a}\cdot\underline{c}-\underline{b}\cdot\underline{c}=\underline{c}\cdot(\underline{a}-\underline{b})=0.$$

אבל $\underline{a}-\underline{b}=\overrightarrow{BA}$, ולכן $\overrightarrow{HC}\cdot\overrightarrow{BA}=0$: הישר $HC$ מאונך ל-$AB$. כלומר $H$ נמצאת גם על הגובה מ-$C$. $\blacksquare$

(אם $H=C$, למשל במשולש ישר זווית ב-$C$, $\underline{c}=\underline{0}$ והטענה מתקיימת מיד.)

### דוגמה 3 [מקורית]: אלכסון הקובייה

**שאלה.** בקובייה $ABCDA'B'C'D'$ (אורך המקצוע $a$) נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. הוכיחו שהאלכסון $AC'$ מאונך למישור $A'BD$.

**פתרון.** בקובייה $|\underline{u}|=|\underline{v}|=|\underline{w}|=a$ ושלושת הווקטורים מאונכים זה לזה, ולכן $\underline{u}\cdot\underline{v}=\underline{u}\cdot\underline{w}=\underline{v}\cdot\underline{w}=0$.

מביעים: $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$. במישור $A'BD$ ניקח שני וקטורים: $\overrightarrow{BD}=\underline{v}-\underline{u}$ ו-$\overrightarrow{BA'}=\underline{w}-\underline{u}$.

לפי כלי 5 (מקדמים באותו מקום):

$$\overrightarrow{AC'}\cdot\overrightarrow{BD}=(1)(-1)a^2+(1)(1)a^2+(1)(0)a^2=0,$$

$$\overrightarrow{AC'}\cdot\overrightarrow{BA'}=(1)(-1)a^2+(1)(0)a^2+(1)(1)a^2=0.$$

הווקטורים $\overrightarrow{BD}$ ו-$\overrightarrow{BA'}$ אינם מקבילים (המקדמים של $\underline{v}$ בהם הם $1$ ו-$0$, ושל $\underline{w}$ הם $0$ ו-$1$: אחד אינו כפולה של השני). לפי משפט 1, $AC'\perp$ מישור $A'BD$. $\blacksquare$

### דוגמה 4 [בגרות]: האלכסון והמישור

**מקור:** קיץ תשפ"ג (2023), מועד א', שאלון 035572, שאלה 2, סעיף א.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2023/6/HEB/35572.pdf` (עמ' 3 בקובץ).
נוסח השאלה: "בסרטוט שלפניכם מתוארת הקובייה $ABCDA'B'C'D'$. נסמן: $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. **א.** הוכיחו כי האלכסון $CA'$ מאונך למישור $BC'D$."
הסרטוט שבשאלון מתואר כאן במילים: קובייה, עם $ABCD$ בסיס תחתון ו-$A'B'C'D'$ בסיס עליון מעליו. סעיף ב (נקודה $E$ מפגש התיכונים במשולש $BC'D$) שייך לשיעור 02, וסעיפים ג–ה (קואורדינטות, ישר החיתוך והצגה פרמטרית של מישור) לשיעורים מאוחרים יותר.

**פתרון.** מחשבים מנקודה $A$: $\overrightarrow{AC}=\underline{u}+\underline{v}$ ו-$\overrightarrow{AA'}=\underline{w}$, ולכן

$$\overrightarrow{CA'}=\overrightarrow{AA'}-\overrightarrow{AC}=\underline{w}-\underline{u}-\underline{v}.$$

במישור $BC'D$ ניקח את $\overrightarrow{BD}=\underline{v}-\underline{u}$ ואת $\overrightarrow{BC'}=\overrightarrow{BC}+\overrightarrow{CC'}=\underline{v}+\underline{w}$.

בקובייה, שלושת הווקטורים מאונכים זה לזה ושווים באורכם: $|\underline{u}|=|\underline{v}|=|\underline{w}|=a$. לפי כלי 5:

$$\overrightarrow{CA'}\cdot\overrightarrow{BD}=(-1)(-1)a^2+(-1)(1)a^2+(1)(0)a^2=0,$$

$$\overrightarrow{CA'}\cdot\overrightarrow{BC'}=(-1)(0)a^2+(-1)(1)a^2+(1)(1)a^2=0.$$

הווקטורים $\overrightarrow{BD}$ ו-$\overrightarrow{BC'}$ אינם מקבילים (ב-$\overrightarrow{BC'}$ יש רכיב $\underline{w}$, וב-$\overrightarrow{BD}$ אין, ולכן אף אחד מהם אינו כפולה של השני). $CA'$ מאונך לשני ישרים לא מקבילים במישור $BC'D$, ולכן, לפי משפט 1, מאונך למישור. $\blacksquare$

### דוגמה 5 [מקורית]: משפט המשופע וההיטל בפירמידה

**שאלה.** בפירמידה $SABCD$ הבסיס $ABCD$ הוא מלבן, ו-$SA$ ניצב למישור הבסיס. הוכיחו ש-$SB\perp BC$.

**פתרון.** נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$, $\underline{w}=\overrightarrow{AS}$. במלבן $\underline{u}\cdot\underline{v}=0$, וכי $SA$ ניצב לבסיס, $\underline{w}\cdot\underline{u}=\underline{w}\cdot\underline{v}=0$. כלומר שלושת הווקטורים מאונכים זה לזה.

$\overrightarrow{SB}=\overrightarrow{AB}-\overrightarrow{AS}=\underline{u}-\underline{w}$, ו-$\overrightarrow{BC}=\overrightarrow{AD}=\underline{v}$. לפי כלי 5:

$$\overrightarrow{SB}\cdot\overrightarrow{BC}=(\underline{u}-\underline{w})\cdot\underline{v}=\underline{u}\cdot\underline{v}-\underline{w}\cdot\underline{v}=0-0=0.$$

לכן $SB\perp BC$. $\blacksquare$

**הערה.** זו בדיוק משפט המשופע וההיטל: $SB$ משופע לבסיס, $AB$ היטלו, ו-$BC$ ישר בבסיס. כי $BC\perp AB$, גם $BC\perp SB$. ההוכחה הווקטורית אינה נשענת על המשפט: היא מחזירה בקצרה את הטיעון שלו (המכפלה עם $\underline{w}$ מתאפסת).

### דוגמה 6 [מקורית]: ניצבות עם פרמטר

**שאלה.** בתיבה $ABCDA'B'C'D'$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$, ונתון $|\underline{u}|=2$, $|\underline{v}|=3$, $|\underline{w}|^2=10$. הנקודה $P$ על המקצוע $BB'$ מקיימת $\overrightarrow{BP}=t\cdot\underline{w}$, כאשר $0\le t\le1$. מצאו את $t$ כך ש-$DP\perp AC'$.

**פתרון.** $\overrightarrow{DP}=\overrightarrow{DA}+\overrightarrow{AB}+\overrightarrow{BP}=-\underline{v}+\underline{u}+t\underline{w}$ ו-$\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$. בתיבה הווקטורים מאונכים זה לזה, ולכן לפי כלי 5:

$$\overrightarrow{DP}\cdot\overrightarrow{AC'}=(1)(1)|\underline{u}|^2+(-1)(1)|\underline{v}|^2+t\cdot1\cdot|\underline{w}|^2=4-9+10t.$$

המכפלה היא $0$ כאשר $10t=5$, כלומר $t=\frac{1}{2}$. זה בתחום $0\le t\le1$, ולכן $P$ היא אמצע $BB'$ והפתרון יחיד.

**הערה.** כך נראות שאלות שבהן "נתון ניצבות, מצאו ערך": הניצבות הופכת למשוואה במכפלה סקלרית. (השוו לתרגיל ג1.)

---

## תרגול מדורג

### רמה א: בסיסי

**א1 [מקורית].** נתון $|\underline{u}|=3$, $|\underline{v}|=4$ ו-$\underline{u}\cdot\underline{v}=0$. חשבו $|\underline{u}+\underline{v}|$ ואת $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})$.

**א2 [מקורית].** נתון $|\underline{u}|=2$, $|\underline{v}|=1$ ו-$\underline{u}\cdot\underline{v}=0$. חשבו $(2\underline{u}+\underline{v})\cdot(\underline{u}-2\underline{v})$.

**א3 [מקורית].** נתון $\underline{u}\perp\underline{v}$ ו-$|\underline{u}|=|\underline{v}|$. הוכיחו ש-$\underline{u}+\underline{v}\perp\underline{u}-\underline{v}$.

**א4 [מקורית].** הווקטור $\underline{w}$ מאונך ל-$\underline{u}$ ול-$\underline{v}$. הראו ש-$\underline{w}$ מאונך ל-$3\underline{u}-5\underline{v}$ ול-$-\underline{u}+4\underline{v}$. מה זה אומר, אם $\underline{u}$ ו-$\underline{v}$ אינם מקבילים?

**א5 [מקורית].** בקובייה $ABCDA'B'C'D'$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. הראו ש-$AA'\perp BD$ וש-$AA'\perp AC$. האם $AA'\perp AC'$?

### רמה ב: בינוני

**ב1 [מקורית].** בתיבה $ABCDA'B'C'D'$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$, ו-$|\underline{u}|=a$, $|\underline{v}|=b$, $|\underline{w}|=c$.
1. מצאו תנאי על $a,b,c$ כך ש-$AC'\perp BD$.
2. מצאו תנאי על $a,b,c$ כך ש-$AC'\perp B'D$.
3. האם יתכנו שני התנאים יחד?

**ב2 [בגרות].**
**מקור:** חורף תשפ"ה (2025), מועד חורף, שאלון 035572, שאלה 2, סעיף א.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2025/1/HEB/35572.pdf` (עמ' 3 בקובץ).
נוסח השאלה: "בסרטוט שלפניכם פירמידה משולשת $SABC$. הנקודה $E$ היא אמצע המקצוע $BC$. נסמן: $\overrightarrow{AE}=\underline{u}$, $\overrightarrow{EC}=\underline{v}$. נתון: $|\underline{u}+\underline{v}|=|\underline{u}-\underline{v}|$. **א.** הוכיחו כי $\overrightarrow{AE}$ מאונך ל-$\overrightarrow{BC}$."
הסרטוט מתואר במילים: פירמידה משולשת עם קודקוד $S$ למעלה, בסיס $ABC$, והנקודה $E$ על $BC$, מתחת ל-$S$. סעיפים ב–ד (קואורדינטות, הצגה פרמטרית ונפחים) שייכים לשיעורים מאוחרים יותר.

**ב3 [מקורית].** בפירמידה משולשת $SABC$ הקטע $SA$ ניצב למישור $ABC$. נתון ש-$BC\perp SB$. הוכיחו ש-$BC\perp AB$.

**ב4 [מקורית].** $ABCD$ מקבילית, $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הוכיחו: האלכסונים $AC$ ו-$BD$ מאונכים זה לזה אם ורק אם $|\underline{u}|=|\underline{v}|$ (כלומר המקבילית מעוין).

**ב5 [מקורית].** בטטראדר משוכלל $ABCD$ (כל ששת המקצועות שווים באורך $a$, וכל פאה משולש שווה צלעות) נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$. הוכיחו ש-$AB\perp CD$. (רמז: הזווית בין שני מקצועות היוצאים מאותו קודקוד היא $60^{\circ}$.)

**ב6 [מקורית].** $ABCD$ מקבילית, $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הוכיחו ש-$|AC|^2+|BD|^2=2\left(|AB|^2+|AD|^2\right)$. מה קורה למשפט כשהמקבילית היא מלבן?

### רמה ג: ברמת בגרות

**ג1 [בגרות].**
**מקור:** קיץ תשפ"ו (2026), מועד א', שאלון 035572, שאלה 2, סעיף ד (עם נתוני הפתיחה של השאלה והגדרת הנקודה $M$ שלפני סעיף ב).
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2026/6/HEB/35572.pdf` (עמ' 3 בקובץ).
נוסח השאלה: "בסרטוט שלפניכם תיבה $ABCDA'B'C'D'$. נסמן: $\overrightarrow{AD}=\underline{u}$, $\overrightarrow{AB}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. הנקודה $E$ היא אמצע המקצוע $BB'$." נתון שלפני סעיף ב: "הנקודה $M$ מקיימת $\overrightarrow{BM}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}+\frac{1}{12}\underline{w}$." סעיף ד: "נתון כי $|\underline{w}|=4$ והווקטור $\overrightarrow{BM}$ מאונך למישור $AEC$. מצאו את הערך של $|\underline{u}|$ ואת הערך של $|\underline{v}|$."
הסרטוט מתואר במילים: תיבה עם בסיס תחתון $ABCD$ ובסיס עליון $A'B'C'D'$. הנקודות $E$ ו-$M$ אינן מסומנות בסרטוט. סעיפים א–ב (הבעת $\overrightarrow{EA}$, $\overrightarrow{EC}$ ו-$\overrightarrow{EM}$) מובאים בשיעור 02 (דוגמה 5), סעיף ג (מציאת מקדמים ושייכות למישור) בשיעור 03 (דוגמה 4), וסעיף ה (מרחק מנקודה למישור) שייך לשיעור מאוחר יותר.

**ג2 [מקורית].** בפירמידה $SABCD$ בסיסה $ABCD$ מקבילית ו-$SA$ ניצב למישור הבסיס. נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AS}=\underline{w}$.
1. נתון $SC\perp BD$. הוכיחו ש-$|\underline{u}|=|\underline{v}|$.
2. הסיקו ש-$BD$ ניצב למישור $SAC$.

**ג3 [מקורית].** בטטראדר $ABCD$ נתון $AB\perp CD$ ו-$AC\perp BD$. הוכיחו ש-$AD\perp BC$.

---

## פתרונות מפורטים

### פתרון א1

$|\underline{u}+\underline{v}|^2=|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2=9+0+16=25$, ולכן $|\underline{u}+\underline{v}|=5$.

$(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=|\underline{u}|^2-|\underline{v}|^2=9-16=-7$.

(הווקטורים $\underline{u}+\underline{v}$ ו-$\underline{u}-\underline{v}$ אינם מאונכים, כי $|\underline{u}|\neq|\underline{v}|$.)

### פתרון א2

$(2\underline{u}+\underline{v})\cdot(\underline{u}-2\underline{v})=2|\underline{u}|^2-4\,\underline{u}\cdot\underline{v}+\underline{v}\cdot\underline{u}-2|\underline{v}|^2=2\cdot4-0+0-2\cdot1=6$.

### פתרון א3

לפי טריק ב: $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=|\underline{u}|^2-|\underline{v}|^2=0$, כי $|\underline{u}|=|\underline{v}|$.

שני הווקטורים שונים מאפס: $|\underline{u}+\underline{v}|^2=|\underline{u}|^2+|\underline{v}|^2=2|\underline{u}|^2>0$, וכך גם $|\underline{u}-\underline{v}|^2=2|\underline{u}|^2$. לכן המכפלה $0$ אומרת שהם מאונכים. (גאומטרית: אלכסוני ריבוע מאונכים.)

### פתרון א4

$\underline{w}\cdot(3\underline{u}-5\underline{v})=3\,(\underline{w}\cdot\underline{u})-5\,(\underline{w}\cdot\underline{v})=0-0=0$. באותו אופן $\underline{w}\cdot(-\underline{u}+4\underline{v})=-0+0=0$.

אם $\underline{u}$ ו-$\underline{v}$ אינם מקבילים, כל וקטור במישור שלהם הוא $s\underline{u}+t\underline{v}$, ו-$\underline{w}\cdot(s\underline{u}+t\underline{v})=0$. כלומר $\underline{w}$ ניצב לכל וקטור במישור: זה בדיוק משפט 1.

### פתרון א5

בקובייה שלושת הווקטורים מאונכים זה לזה ואורכם $a$.

$\overrightarrow{AA'}\cdot\overrightarrow{BD}=\underline{w}\cdot(\underline{v}-\underline{u})=\underline{w}\cdot\underline{v}-\underline{w}\cdot\underline{u}=0$.

$\overrightarrow{AA'}\cdot\overrightarrow{AC}=\underline{w}\cdot(\underline{u}+\underline{v})=0$.

$\overrightarrow{AA'}\cdot\overrightarrow{AC'}=\underline{w}\cdot(\underline{u}+\underline{v}+\underline{w})=|\underline{w}|^2=a^2\neq0$. לכן $AA'$ אינו מאונך ל-$AC'$.

(אפשר גם לראות: $AA'\perp BD$ ו-$AA'\perp AC$ הם שני ישרים לא מקבילים בבסיס, ולכן $AA'$ ניצב למישור $ABCD$.)

### פתרון ב1

לפי כלי 5, עם הווקטורים המאונכים $\underline{u},\underline{v},\underline{w}$ שאורכיהם $a,b,c$:

1. $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. המכפלה: $-a^2+b^2$. אפס אם ורק אם $a=b$ (הבסיס הוא ריבוע).
2. $\overrightarrow{B'D}=\overrightarrow{AD}-\overrightarrow{AB'}=\underline{v}-(\underline{u}+\underline{w})=\underline{v}-\underline{u}-\underline{w}$. המכפלה עם $\underline{u}+\underline{v}+\underline{w}$: $-a^2+b^2-c^2$. אפס אם ורק אם $b^2=a^2+c^2$.
3. לא. אם $a=b$, התנאי השני $b^2=a^2+c^2$ נותן $c^2=0$, אבל $c=|\underline{w}|>0$. לכן שני התנאים אינם מתקיימים יחד. (התנאי השני יכול להתקיים לבדו, למשל $a=3$, $b=5$, $c=4$: $25=9+16$.)

### פתרון ב2 (חורף תשפ"ה 2025, שאלה 2 סעיף א)

מהנתון $|\underline{u}+\underline{v}|^2=|\underline{u}-\underline{v}|^2$. לפי טריק א, הפרש הריבועים הוא $4\,\underline{u}\cdot\underline{v}$, ולכן

$$4\,\underline{u}\cdot\underline{v}=0\quad\Rightarrow\quad\underline{u}\cdot\underline{v}=0.$$

$E$ אמצע $BC$ ו-$\overrightarrow{EC}=\underline{v}$, ולכן $\overrightarrow{BE}=\underline{v}$ וגם $\overrightarrow{BC}=\overrightarrow{BE}+\overrightarrow{EC}=2\underline{v}$.

אם כן, $\overrightarrow{AE}\cdot\overrightarrow{BC}=\underline{u}\cdot2\underline{v}=2\,(\underline{u}\cdot\underline{v})=0$. שני הווקטורים שונים מאפס ($A$ אינה על $BC$ במשולש, ו-$BC\neq0$). לכן $AE\perp BC$. $\blacksquare$

(בפירמידה זו $AE$ הוא תיכון במשולש $ABC$, והוכחנו שהוא גם גובה. מכאן $AB=AC$, אבל זה כבר לא נדרש בסעיף.)

### פתרון ב3

נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{BC}$, $\underline{w}=\overrightarrow{AS}$. כי $SA\perp$ מישור $ABC$, $\underline{w}\cdot\underline{u}=0$ ו-$\underline{w}\cdot\underline{v}=0$ (שני הווקטורים במישור).

$\overrightarrow{SB}=\overrightarrow{AB}-\overrightarrow{AS}=\underline{u}-\underline{w}$. הנתון $BC\perp SB$ אומר:

$$0=\overrightarrow{SB}\cdot\overrightarrow{BC}=(\underline{u}-\underline{w})\cdot\underline{v}=\underline{u}\cdot\underline{v}-\underline{w}\cdot\underline{v}=\underline{u}\cdot\underline{v}.$$

לכן $\overrightarrow{AB}\cdot\overrightarrow{BC}=0$ ו-$BC\perp AB$. $\blacksquare$

(זה ההפך של דוגמה 5: ההיטל ניצב לישר אם המשופע ניצב לו.)

### פתרון ב4

$\overrightarrow{AC}=\underline{u}+\underline{v}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. לפי טריק ב:

$$\overrightarrow{AC}\cdot\overrightarrow{BD}=|\underline{v}|^2-|\underline{u}|^2.$$

המכפלה היא $0$ אם ורק אם $|\underline{u}|=|\underline{v}|$. האלכסונים שונים מאפס, ולכן $AC\perp BD$ אם ורק אם $|\underline{u}|=|\underline{v}|$, כלומר $AB=AD$. מקבילית שבה שתי צלעות סמוכות שוות היא מעוין. $\blacksquare$

### פתרון ב5

כי הזווית בין $\underline{u}$ ל-$\underline{v}$ היא $60^{\circ}$ והאורכים $a$: $\underline{u}\cdot\underline{v}=a\cdot a\cdot\cos60^{\circ}=\frac{a^2}{2}$. כך גם $\underline{u}\cdot\underline{w}=\frac{a^2}{2}$.

$\overrightarrow{CD}=\overrightarrow{AD}-\overrightarrow{AC}=\underline{w}-\underline{v}$. לכן

$$\overrightarrow{AB}\cdot\overrightarrow{CD}=\underline{u}\cdot\underline{w}-\underline{u}\cdot\underline{v}=\frac{a^2}{2}-\frac{a^2}{2}=0.$$

$AB\perp CD$. $\blacksquare$

(כך גם $AC\perp BD$ ו-$AD\perp BC$: בטטראדר משוכלל כל זוג מקצועות נגדיים מאונכים. זה לא נראה בעין, והמכפלה הסקלרית מראה זאת בשורה אחת.)

### פתרון ב6

$\overrightarrow{AC}=\underline{u}+\underline{v}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. לפי הפתיחה בסעיף 2:

$$|AC|^2+|BD|^2=\left(|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2\right)+\left(|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2\right)=2|\underline{u}|^2+2|\underline{v}|^2.$$

וזה $2\left(|AB|^2+|AD|^2\right)$. $\blacksquare$

במלבן $|AC|=|BD|$ (טריק א, כי $\underline{u}\cdot\underline{v}=0$), ולכן $2|AC|^2=2\left(|AB|^2+|AD|^2\right)$, כלומר $|AC|^2=|AB|^2+|AD|^2$. זה משפט פיתגורס במלבן.

### פתרון ג1 (קיץ תשפ"ו 2026, מועד א', שאלה 2 סעיף ד)

בתיבה $\underline{u}=\overrightarrow{AD}$, $\underline{v}=\overrightarrow{AB}$, $\underline{w}=\overrightarrow{AA'}$ יוצאים מ-$A$ ומאונכים זה לזה. מסעיף א (ראו שיעור 02, דוגמה 5): $\overrightarrow{EA}=-\underline{v}-\frac{1}{2}\underline{w}$, $\overrightarrow{EC}=\underline{u}-\frac{1}{2}\underline{w}$, ונתון $\overrightarrow{BM}=\frac{1}{6}\underline{u}-\frac{2}{3}\underline{v}+\frac{1}{12}\underline{w}$.

כי $BM\perp$ מישור $AEC$, $BM$ מאונך לכל ישר במישור, ובפרט ל-$EA$ ול-$EC$ (כלי 3). לפי כלי 5:

$$\overrightarrow{BM}\cdot\overrightarrow{EA}=\left(-\frac{2}{3}\right)(-1)|\underline{v}|^2+\frac{1}{12}\left(-\frac{1}{2}\right)|\underline{w}|^2=\frac{2}{3}|\underline{v}|^2-\frac{1}{24}|\underline{w}|^2=0.$$

מ-$|\underline{w}|=4$: $\frac{2}{3}|\underline{v}|^2=\frac{16}{24}=\frac{2}{3}$, ולכן $|\underline{v}|^2=1$ ו-$|\underline{v}|=1$.

$$\overrightarrow{BM}\cdot\overrightarrow{EC}=\frac{1}{6}|\underline{u}|^2+\frac{1}{12}\left(-\frac{1}{2}\right)|\underline{w}|^2=\frac{1}{6}|\underline{u}|^2-\frac{1}{24}|\underline{w}|^2=0.$$

$\frac{1}{6}|\underline{u}|^2=\frac{16}{24}=\frac{2}{3}$, ולכן $|\underline{u}|^2=4$ ו-$|\underline{u}|=2$.

**תשובה:** $|\underline{u}|=2$, $|\underline{v}|=1$.

(במכפלה הראשונה התאפסו המכפלות של $\underline{u}$ עם $\underline{v}$ ו-$\underline{w}$, ובשנייה אלה של $\underline{v}$ עם $\underline{u}$ ו-$\underline{w}$. בדיקה: עם $|\underline{u}|=2$, $|\underline{v}|=1$, $|\underline{w}|=4$ שתי המכפלות יוצאות $0$.)

### פתרון ג2

1. כי $SA\perp$ בסיס, $\underline{w}\cdot\underline{u}=\underline{w}\cdot\underline{v}=0$. $\overrightarrow{SC}=\overrightarrow{AC}-\overrightarrow{AS}=\underline{u}+\underline{v}-\underline{w}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. נפתח:
   $$\overrightarrow{SC}\cdot\overrightarrow{BD}=(\underline{u}+\underline{v})\cdot(\underline{v}-\underline{u})-\underline{w}\cdot(\underline{v}-\underline{u})=|\underline{v}|^2-|\underline{u}|^2-0.$$
   הנתון $SC\perp BD$ נותן $|\underline{v}|^2=|\underline{u}|^2$, כלומר $|\underline{u}|=|\underline{v}|$. (שימו לב: המכפלה $\underline{u}\cdot\underline{v}$ הופיעה פעמיים בפתיחה, פעם בסימן $+$ ופעם בסימן $-$, ונעלמה.)
2. מ-1 הבסיס הוא מעוין, ולפי ב4 $BD\perp AC$. כי $SA\perp$ הבסיס, $BD\perp SA$. הישרים $AC$ ו-$SA$ אינם מקבילים (הם נחתכים ב-$A$ ואינם על ישר אחד), ושניהם במישור $SAC$. לפי משפט 1, $BD\perp$ מישור $SAC$. $\blacksquare$

### פתרון ג3

נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$, $\underline{w}=\overrightarrow{AD}$. אז $\overrightarrow{CD}=\underline{w}-\underline{v}$, $\overrightarrow{BD}=\underline{w}-\underline{u}$ ו-$\overrightarrow{BC}=\underline{v}-\underline{u}$. הנתונים:

- $AB\perp CD$: $\underline{u}\cdot(\underline{w}-\underline{v})=0$, כלומר $\underline{u}\cdot\underline{w}=\underline{u}\cdot\underline{v}$.
- $AC\perp BD$: $\underline{v}\cdot(\underline{w}-\underline{u})=0$, כלומר $\underline{v}\cdot\underline{w}=\underline{u}\cdot\underline{v}$.

לכן $\underline{u}\cdot\underline{w}=\underline{v}\cdot\underline{w}$, ומכאן

$$\overrightarrow{AD}\cdot\overrightarrow{BC}=\underline{w}\cdot(\underline{v}-\underline{u})=\underline{w}\cdot\underline{v}-\underline{w}\cdot\underline{u}=0.$$

$AD\perp BC$. $\blacksquare$

(זה אותו טיעון כמו פגישת הגבהים בדוגמה 2, בשלושה ממדים.)

---

## טעויות נפוצות

1. **מכפלה סקלרית אפס בלי להסתכל על הווקטורים.** $\underline{u}\cdot\underline{v}=0$ אומר ניצבות רק אם שני הווקטורים שונים מאפס. אם $\underline{u}=\underline{0}$ המכפלה היא $0$ תמיד.
2. **ישר מאונך לישר אחד בלבד.** $\ell\perp AB$ אינו מספיק כדי ש-$\ell\perp$ המישור. צריך **שני** ישרים, ושהם **לא מקבילים**. אם $AC$ ו-$AD$ על ישר אחד, שני אנכים אליהם אינם מוכיחים כלום.
3. **לשכוח לומר שהווקטורים לא מקבילים.** בבגרות, כתבו במפורש: "$\overrightarrow{BD}$ ו-$\overrightarrow{BC'}$ אינם מקבילים", ואם צריך, הסבירו למה.
4. **לכתוב $\underline{u}\cdot\underline{v}=|\underline{u}||\underline{v}|$ בלי לבדוק.** זה נכון רק לווקטורים באותו כיוון. בלי זווית ידועה, משאירים $\underline{u}\cdot\underline{v}$ כסימן.
5. **לשכוח שמכפלות מעורבות לא תמיד מתאפסות.** כלי 5 (מקדמים באותו מקום) נכון רק כשהווקטורים מאונכים זה לזה, כמו בקובייה, בתיבה ובפירמידה שגובהה $SA$ עם בסיס מלבן. בבסיס מקבילית כללית $\underline{u}\cdot\underline{v}\neq0$ ואי אפשר למחוק אותו.
6. **סימן במכפלה.** $\overrightarrow{BD}=\underline{v}-\underline{u}$ ולא $\underline{u}-\underline{v}$. סימן שגוי משנה את המכפלה, ואת התוצאה בשאלות של ערך (כמו ג1).
7. **לבלבל בין "גובה" לניצבות לכל ישר.** כשכתוב "$SA$ גובה", $\overrightarrow{AS}$ מאונך לכל וקטור **בבסיס** ($\overrightarrow{AB}$, $\overrightarrow{AD}$, $\overrightarrow{BD}$ וכל צירוף שלהם). הוא אינו מאונך ל-$\overrightarrow{SB}$ או ל-$\overrightarrow{SC}$.
8. **שימוש בגרסה הלא נכונה של משפט המשופע.** המשפט מדבר על ישר **במישור** של ההיטל. $SB\perp BC$ בגלל ש-$BC$ בבסיס ו-$BC\perp AB$. לא כל ישר מאונך ל-$AB$ מאונך גם ל-$SB$.
9. **להסיק ניצבות מהסרטוט.** בקובייה ובתיבה המקצועות היוצאים מקודקוד מאונכים בהגדרה, אבל בפירמידה כללית צריך נתון ("$SA$ גובה", "הבסיס מלבן"). זווית שנראית ישרה בציור אינה נתון.

---

## מבדק הבנה

**1.** מתי $\underline{u}+\underline{v}$ מאונך ל-$\underline{u}-\underline{v}$?

<details>
<summary>תשובה</summary>

כאשר $|\underline{u}|=|\underline{v}|$, כי $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=|\underline{u}|^2-|\underline{v}|^2$.

</details>

**2.** מה צריך להראות כדי להוכיח שישר ניצב למישור?

<details>
<summary>תשובה</summary>

שהישר מאונך לשני ישרים לא מקבילים במישור, כלומר המכפלה הסקלרית של וקטור הכיוון שלו עם כל אחד משני הווקטורים היא $0$, והווקטורים האלה אינם מקבילים.

</details>

**3.** נתון $\underline{u}\perp\underline{v}$, $|\underline{u}|=5$, $|\underline{v}|=12$. מצאו $|\underline{u}+\underline{v}|$.

<details>
<summary>תשובה</summary>

$|\underline{u}+\underline{v}|^2=25+0+144=169$, ולכן $|\underline{u}+\underline{v}|=13$.

</details>

**4.** $\underline{w}$ מאונך ל-$\underline{u}$ ול-$\underline{v}$. מהי $\underline{w}\cdot(2\underline{u}-3\underline{v})$, ולמה?

<details>
<summary>תשובה</summary>

$0$, כי $\underline{w}\cdot(2\underline{u}-3\underline{v})=2\,(\underline{w}\cdot\underline{u})-3\,(\underline{w}\cdot\underline{v})=0-0$.

</details>

**5.** בהוכחה בשאלה ב2, למה מהשוויון $|\underline{u}+\underline{v}|=|\underline{u}-\underline{v}|$ נובע $\underline{u}\cdot\underline{v}=0$?

<details>
<summary>תשובה</summary>

מעלים בריבוע ופותחים: $|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2=|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2$. מכאן $4\,\underline{u}\cdot\underline{v}=0$.

</details>

**6.** תלמיד כתב: "$AB\perp AC$ ו-$AB\perp AD$, ולכן $AB$ ניצב למישור $ACD$". מתי זו טעות?

<details>
<summary>תשובה</summary>

כאשר $A$, $C$, $D$ על ישר אחד (או $AC\parallel AD$). אז אין מישור יחיד $ACD$, והניצבות לישר אחד אינה גוררת ניצבות לכל מישור שמכיל אותו. הנימוק נכון רק אם $AC$ ו-$AD$ אינם מקבילים.

</details>

**7.** נתון $|\underline{u}|=1$, $|\underline{v}|=2$ ו-$\underline{u}\cdot\underline{v}=0$. הוכיחו ש-$\underline{u}+\underline{v}$ אינו מאונך ל-$\underline{u}-\underline{v}$.

<details>
<summary>תשובה</summary>

$(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=|\underline{u}|^2-|\underline{v}|^2=1-4=-3\neq0$. שני הווקטורים שונים מאפס, ולכן הם אינם מאונכים.

</details>

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"ב – חמש יח"ל", משרד החינוך. פרק הווקטורים, סעיף 13 (עמ' 5: "שימוש בווקטורים להוכחת המשפטים", עם שני המשפטים שהובאו כדוגמה ועם "וגם הוכחה באמצעות וקטורים של משפטים נוספים שכבר הוכחו בעבר"); דגש 4 (פתיחתו בעמ' 5 והמשפט על ישר ומישור בראש עמ' 6); סעיף 11 (המכפלה הסקלרית, עמ' 4); נספח 2, דוגמה 16 (עמ' 22). השמות "כלי 1" עד "כלי 5", ההוכחות וסדר ההסברים הם של הקורס.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיף 1.3.3 ושורת שיעור 06 בסעיף ג'; רשימת השאלונים והכתובות בסעיף ה'.
- **שאלוני בגרות שצוטטו** (שאלון 035572, אתר משרד החינוך). בכל שאלה הובאו רק הסעיפים שמתאימים לשיעור:
  - קיץ תשפ"ג (2023), מועד א', שאלה 2 סעיף א (דוגמה 4): `https://meyda.education.gov.il/sheeloney_bagrut/2023/6/HEB/35572.pdf`
  - חורף תשפ"ה (2025), שאלה 2 סעיף א (תרגיל ב2): `https://meyda.education.gov.il/sheeloney_bagrut/2025/1/HEB/35572.pdf`
  - קיץ תשפ"ו (2026), מועד א', שאלה 2 סעיף ד (תרגיל ג1): `https://meyda.education.gov.il/sheeloney_bagrut/2026/6/HEB/35572.pdf`
- **על הציטוט:** נוסח השאלות הועתק מקובצי השאלונים. הסרטוטים אינם מובאים, ובמקומם יש תיאור במילים. סימון הווקטורים הותאם לסימון של הקורס ($\overrightarrow{AB}$, $\underline{u}$), שהוא גם הסימון שבשאלונים.
- **שאלות מקוריות:** דוגמאות 3, 5 ו-6 ותרגילים א1–א5, ב1, ב3–ב6, ג2 וג3 נכתבו עבור הקורס. תרגיל ג2 ברוח שאלה 2 סעיף ב בקיץ תשפ"ה (2025), מועד א', אבל אינו העתק שלה.
- **משפטים מהתוכנית:** דוגמאות 1 ו-2 הן משפטים מנספח 2, דוגמה 16 (סעיפים 1 ו-5, עמ' 22). ההוכחות הן של הקורס.
- **פתרונות:** כל הפתרונות נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/06-dot-product-proofs.py`). לא נמצאו פתרונות רשמיים לשאלונים (ראו מפת הקורס), ולכן הפתרונות לתרגילי הבגרות אינם פתרונות רשמיים.

**הערות ⚠ על התוכנית**

- ⚠ סעיף 13 בתוכנית (עמ' 5) מנסח את המשפט "לא מקבילים במישור", ודגש 4 (עמ' 5–6) מנסח אותו "שני ישרים שונים שעוברים דרך עקבו". שתי הנוסחאות אינן זהות. בשיעור הוכחנו את הגרסה הכללית (משפט 1) ואמרנו שהיא מכסה את השנייה, אבל לא ידוע לנו איזו גרסה נדרשת בציון הבגרות.
- ⚠ התוכנית מציינת את המשפטים אך לא מגדירה "משופע" ו"היטל". ההגדרות בשיעור (סעיף 4) הן של הקורס, בנוסח המקובל בגאומטריה של המרחב.
- ⚠ התוכנית (סעיף 13, ומפת הקורס 0.2.2) אינה מפרטת אילו משפטי גאומטריה מותר להסתמך עליהם בהוכחה וקטורית בלי הוכחה. מסמכים רשמיים שעשויים לפרט זאת (עקרונות הערכה, רשימת משפטים, דף נוסחאות חדש) לא נקראו בעת כתיבת השיעור (מפת הקורס, פריט D1 בנספח 2). בשיעור לא נטען מה מותר להסתמך עליו. כל ההוכחות כאן מבוססות על הגדרות ועל המשפטים שהוכחו.
- **על דוגמה 16 בנספח 2 (עמ' 22):** הדוגמה כוללת חמישה משפטים. כאן הובאו סעיפים 1 ו-5 (הוכחה במכפלה סקלרית). סעיף 2 (מקבילית ואלכסונים), סעיף 3 (קטע אמצעים) וסעיף 4 (נקודת חיתוך התיכונים) נשענים על צירוף לינארי ושייכים לשיעורים אחרים.
