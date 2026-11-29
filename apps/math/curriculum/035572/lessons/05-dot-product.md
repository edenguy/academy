# שיעור 05: מכפלה סקלרית: זוויות ואורכים

| | |
|---|---|
| **מספר השיעור** | 05 (`05-dot-product`) |
| **נושא** | וקטורים, פרק "מכפלה סקלרית": ההגדרה והשימוש בה לחישוב זוויות ואורכים |
| **סעיפי התוכנית** | סעיף 11 (עמ' 4) וסעיף 12 (עמ' 5) בפרק הווקטורים. במפת הקורס: 1.3.1, 1.3.2 |
| **ידע מקדים** | שיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)); שיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)), לביטוי וקטור כצירוף ליניארי בסעיף 6 ובתרגילים; סינוס, קוסינוס וטנגנס במשולש ישר זווית (מפת הקורס 0.3.1) |
| **זמן משוער** | כ-110 דקות: כ-45 דקות קריאה ודוגמאות, כ-65 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

---

## מטרות

בסוף השיעור תדעו:

1. להגדיר את הזווית בין שני וקטורים, ולמצוא אותה בסרטוט גם כשהווקטורים אינם יוצאים מאותה נקודה.
2. לחשב מכפלה סקלרית של שני וקטורים מתוך האורכים שלהם והזווית ביניהם, ולהסביר למה התוצאה היא מספר ולא וקטור.
3. לקשר בין סימן המכפלה לסוג הזווית (חדה, ישרה, קהה), ולהשתמש בתנאי $\underline{u}\cdot\underline{v}=0$ כתנאי לניצבות.
4. לפתוח סוגריים במכפלה סקלרית, ולהשתמש ב-$\underline{u}\cdot\underline{u}=|\underline{u}|^2$ לחישוב אורך של וקטור.
5. לחשב זווית בין שני וקטורים (או בין שני קטעים במשולש או בגוף) מתוך המכפלה הסקלרית שלהם.
6. לפתור בעיה גאומטרית על ידי הצגת וקטורים באמצעות וקטורי בסיס שאורכיהם והמכפלות הסקלריות ביניהם ידועים.

השיעור אינו משתמש בשיעורי צירים. הנוסחה של המכפלה הסקלרית בשיעורי הצירים היא נושא שיעור 07 ([`07-vectors-coordinates`](07-vectors-coordinates.md)). הוכחות של משפטים על ישר ומישור ניצבים הן נושא שיעור 06 ([`06-dot-product-proofs`](06-dot-product-proofs.md)).

---

## ידע מקדים

משיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)) נשתמש בכל אלה:

- סימון: $\overrightarrow{AB}$ וקטור מ-$A$ ל-$B$; $\underline{u}$ שם של וקטור; $|\underline{u}|$ הגודל (האורך) שלו.
- כלל המשולש $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$, והכלל "סוף פחות התחלה".
- כפל בסקלר: ל-$t\underline{u}$ יש גודל $|t|\cdot|\underline{u}|$, והוא בכיוון $\underline{u}$ אם $t>0$ ובכיוון ההפוך אם $t<0$.
- וקטורים שווים הם וקטורים בעלי אותו גודל ואותו כיוון, ולכן אפשר להזיז וקטור ולצייר אותו מכל נקודה.

מהגאומטריה והטריגונומטריה נשתמש בכל אלה:

- במשולש ישר זווית: $\cos\alpha=\dfrac{\text{ליד}}{\text{יתר}}$.
- $\sin^2\alpha+\cos^2\alpha=1$.
- הערכים של $\cos$ בזוויות הנפוצות, שיובאו בטבלה בסעיף 2.
- משפט הקוסינוסים אינו נדרש כאן. הוא יתקבל בסעיף 5 כתוצאה של המכפלה הסקלרית.

---

## הסבר מלא

### 1. הזווית בין שני וקטורים

למכפלה הסקלרית נחוצה הזווית בין שני וקטורים, ולכן מגדירים אותה קודם.

**הגדרה (בקורס).** נתונים שני וקטורים $\underline{u}$ ו-$\underline{v}$, שאף אחד מהם אינו וקטור האפס. מציירים אותם כך ששני הזנבות באותה נקודה $O$: $\overrightarrow{OP}=\underline{u}$ ו-$\overrightarrow{OQ}=\underline{v}$. **הזווית בין $\underline{u}$ ל-$\underline{v}$** היא הזווית $\angle POQ$. גודלה $\alpha$ מקיים $0^\circ\le\alpha\le180^\circ$.

כמה מקרים:

- אם $\underline{v}$ בכיוון $\underline{u}$, הזווית $0^\circ$.
- אם $\underline{v}$ בכיוון הפוך ל-$\underline{u}$, הזווית $180^\circ$.
- אם הווקטורים ניצבים, הזווית $90^\circ$.

**הזווית בין שני וקטורים שאינם יוצאים מאותה נקודה.** כשלוקחים שני וקטורים מתוך משולש, צריך להזיז את אחד מהם, כי הגדרת הזווית דורשת זנבות צמודים.

נתבונן במשולש $ABC$ ובווקטורים $\overrightarrow{AB}$ ו-$\overrightarrow{BC}$. הראש של הראשון הוא הזנב של השני, ולכן הם "רצים" בזה אחר זה. כדי למצוא את הזווית ביניהם מזיזים את $\overrightarrow{BC}$ כך שזנבו ב-$A$. הווקטור $\overrightarrow{BC}$ יוצא עכשיו מ-$A$ בכיוון שיוצר עם $\overrightarrow{AB}$ זווית של $180^\circ-\angle B$, כאשר $\angle B$ היא הזווית הפנימית של המשולש בקודקוד $B$.

לעומת זאת, $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ יוצאים מאותה נקודה, והזווית ביניהם היא הזווית הפנימית $\angle A$ של המשולש.

כלל מעשי: **כדי למצוא זווית בין שני וקטורים, שמים את הזנבות יחד.** זו הטעות הנפוצה ביותר בנושא (ראו "טעויות נפוצות").

מקרה האפס: לווקטור האפס אין כיוון, ולכן אין זווית בינו לבין וקטור אחר. נטפל בו בסעיף 2.

### 2. ההגדרה של המכפלה הסקלרית

**הגדרה** (סעיף 11 בתוכנית, עמ' 4). המכפלה הסקלרית של $\underline{u}$ ו-$\underline{v}$ היא המספר

$$\underline{u}\cdot\underline{v}=|\underline{u}|\cdot|\underline{v}|\cdot\cos\alpha,$$

כאשר $\alpha$ היא הזווית בין $\underline{u}$ ל-$\underline{v}$. אם אחד הווקטורים הוא וקטור האפס, המכפלה היא $0$.

מה כדאי לשים לב:

- **התוצאה היא מספר, לא וקטור.** לכן קוראים לה "סקלרית". בתוכנית מצוין שהנקודה בצד שמאל היא פעולה בין שני וקטורים, והכפל בצד ימין הוא פעולה בין מספרים (סעיף 11, עמ' 4).
- הסימן $\cdot$ הוא חלק מהסימון: כותבים $\underline{u}\cdot\underline{v}$ ולא $\underline{u}\underline{v}$.
- **הסימן של המכפלה נקבע לפי $\cos\alpha$**, כי האורכים אי-שליליים.

הטבלה הבאה היא כל מה שצריך לדעת על $\cos\alpha$ בשיעור הזה:

| $\alpha$ | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $180^\circ$ |
|---|---|---|---|---|---|---|---|---|---|
| $\cos\alpha$ | $1$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ | $0$ | $-\frac12$ | $-\frac{\sqrt2}{2}$ | $-\frac{\sqrt3}{2}$ | $-1$ |

את הערכים בזוויות קהות מקבלים מהכלל $\cos(180^\circ-\alpha)=-\cos\alpha$. למשל $\cos120^\circ=-\cos60^\circ=-\frac12$.

**מה הסימן אומר על הזווית** (כשאף וקטור אינו האפס):

| הזווית $\alpha$ | $\cos\alpha$ | $\underline{u}\cdot\underline{v}$ |
|---|---|---|
| $0^\circ$ (אותו כיוון) | $1$ | $|\underline{u}||\underline{v}|$ (המכפלה הגדולה ביותר האפשרית) |
| חדה | חיובי | חיובית |
| $90^\circ$ (ניצבים) | $0$ | $0$ |
| קהה | שלילי | שלילית |
| $180^\circ$ (כיוון הפוך) | $-1$ | $-|\underline{u}||\underline{v}|$ (המכפלה הקטנה ביותר האפשרית) |

**ההסכמה על וקטור האפס.** לווקטור האפס אין כיוון, ולכן "הזווית" אינה מוגדרת. ההגדרה של הקורס קובעת $\underline{0}\cdot\underline{v}=0$. זה מתיישב עם הנוסחה, כי $|\underline{0}|=0$. ראו ⚠ במקורות.

**דוגמה קצרה.** אם $|\underline{u}|=3$, $|\underline{v}|=4$ והזווית ביניהם $60^\circ$, אז $\underline{u}\cdot\underline{v}=3\cdot4\cdot\frac12=6$. אם הזווית $120^\circ$, אז $\underline{u}\cdot\underline{v}=3\cdot4\cdot\left(-\frac12\right)=-6$. אותם אורכים, ושני מספרים שונים.

### 3. תכונות של המכפלה הסקלרית

כדי לחשב עם מכפלה סקלרית, ולא רק להציב בהגדרה, נזדקק לכללים. התוכנית אינה מפרטת אותם (ראו ⚠), ולכן נוכיח אותם כאן. ההוכחות קצרות.

**תכונה 1: חילוף.** $\underline{u}\cdot\underline{v}=\underline{v}\cdot\underline{u}$.

הוכחה: הזווית בין $\underline{u}$ ל-$\underline{v}$ שווה לזווית בין $\underline{v}$ ל-$\underline{u}$, והכפל של מספרים חילופי.

**תכונה 2: כפל בסקלר.** לכל מספר $k$ מתקיים $(k\underline{u})\cdot\underline{v}=k\,(\underline{u}\cdot\underline{v})=\underline{u}\cdot(k\underline{v})$.

הוכחה: אם $k=0$, שני הצדדים $0$. אם $k>0$, הווקטור $k\underline{u}$ באותו כיוון כמו $\underline{u}$, ולכן אותה זווית $\alpha$, והאורך $k|\underline{u}|$. מקבלים $k|\underline{u}||\underline{v}|\cos\alpha$. אם $k<0$, הווקטור $k\underline{u}$ בכיוון ההפוך, והזווית היא $180^\circ-\alpha$, וקוסינוס שלה $-\cos\alpha$. האורך $|k||\underline{u}|=-k|\underline{u}|$. מקבלים $(-k)|\underline{u}||\underline{v}|(-\cos\alpha)=k|\underline{u}||\underline{v}|\cos\alpha$.

**תכונה 3: ריבוע של וקטור.** $\underline{u}\cdot\underline{u}=|\underline{u}|^2$.

הוכחה: הזווית בין $\underline{u}$ לעצמו $0^\circ$ ו-$\cos0^\circ=1$, ולכן $\underline{u}\cdot\underline{u}=|\underline{u}||\underline{u}|\cdot1$. (גם עבור וקטור האפס, שני הצדדים $0$.)

**תכונה 4: ניצבות.** אם $\underline{u}$ ו-$\underline{v}$ אינם וקטור האפס, אז
$$\underline{u}\cdot\underline{v}=0\iff\underline{u}\perp\underline{v}.$$

הוכחה: האורכים חיוביים, ולכן המכפלה $0$ אם ורק אם $\cos\alpha=0$, כלומר $\alpha=90^\circ$ (בטווח $0^\circ$ עד $180^\circ$ זו הזווית היחידה עם קוסינוס $0$).

שימו לב: המכפלה יכולה להיות $0$ גם כשאחד הווקטורים הוא וקטור האפס. הניסוח של התכונה כולל את התנאי "אינם וקטור האפס".

**תכונה 5: פילוג.** $\underline{u}\cdot(\underline{v}+\underline{w})=\underline{u}\cdot\underline{v}+\underline{u}\cdot\underline{w}$.

זו התכונה שמאפשרת לפתוח סוגריים, והיא הפחות מובנת מאליה. ההוכחה משתמשת במושג **הרכיב של $\underline{v}$ לאורך $\underline{u}$**.

נניח $\underline{u}\neq\underline{0}$ ונסמן ב-$\ell$ ישר בכיוון $\underline{u}$, מכוון לפי $\underline{u}$. נצייר את $\underline{v}=\overrightarrow{AB}$ ונוריד אנכים מ-$A$ ומ-$B$ אל $\ell$, עם הרגליים $A'$ ו-$B'$. נגדיר את **הרכיב של $\underline{v}$ לאורך $\underline{u}$** כאורך הקטע $A'B'$ עם סימן: חיובי אם $A'\to B'$ בכיוון $\underline{u}$, ושלילי אם בכיוון ההפוך. נסמן אותו $p(\underline{v})$.

במשולש ישר הזווית שנוצר, $|A'B'|=|\underline{v}|\cdot|\cos\alpha|$. ו-$A'\to B'$ בכיוון $\underline{u}$ בדיוק כשהזווית $\alpha$ חדה. לכן
$$p(\underline{v})=|\underline{v}|\cos\alpha,\qquad\text{ולכן}\qquad\underline{u}\cdot\underline{v}=|\underline{u}|\cdot p(\underline{v}).$$

כלומר: **המכפלה הסקלרית היא אורך $\underline{u}$ כפול הרכיב של $\underline{v}$ לאורכו.** (זה גם נותן פירוש גאומטרי: כמה $\underline{v}$ "הולך" בכיוון $\underline{u}$.)

עכשיו נתון $\underline{v}=\overrightarrow{AB}$ ו-$\underline{w}=\overrightarrow{BC}$, כך ש-$\underline{v}+\underline{w}=\overrightarrow{AC}$. לכל נקודה על ישר מכוון יש קואורדינטה, והמרחק המכוון בין שתי נקודות הוא ההפרש בין הקואורדינטות שלהן. לכן
$$\overrightarrow{A'C'}=\overrightarrow{A'B'}+\overrightarrow{B'C'},$$
כלומר $p(\underline{v}+\underline{w})=p(\underline{v})+p(\underline{w})$. מכפילים ב-$|\underline{u}|$ ומקבלים את הפילוג. אם $\underline{u}=\underline{0}$, שני הצדדים $0$. $\blacksquare$

**מסקנה: פתיחת סוגריים.** אפשר לפתוח סוגריים כמו בכפל רגיל, בשמירה על סדר חילופי:
$$(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=\underline{u}\cdot\underline{u}-\underline{u}\cdot\underline{v}+\underline{v}\cdot\underline{u}-\underline{v}\cdot\underline{v}=|\underline{u}|^2-|\underline{v}|^2.$$

**מה אסור.** הכפל הסקלרי הוא פעולה בין שני וקטורים, והתוצאה היא מספר. לכן $(\underline{u}\cdot\underline{v})\cdot\underline{w}$ אינו מוגדר כמכפלה סקלרית (מספר כפול וקטור הוא כפל בסקלר, וזו פעולה אחרת), ואין "חוק קיבוץ". וגם אי אפשר "לצמצם": מ-$\underline{u}\cdot\underline{v}=\underline{u}\cdot\underline{w}$ אין להסיק $\underline{v}=\underline{w}$.

### 4. אורך של וקטור ושל קטע

מתכונה 3: $|\underline{u}|=\sqrt{\underline{u}\cdot\underline{u}}$. כדי למצוא אורך, מחשבים את ריבוע האורך ואז מוציאים שורש. זה שימוש ראשון של המכפלה הסקלרית (סעיף 12 בתוכנית, עמ' 5: "חישוב ... אורכים").

בפרט, כשצריך את האורך של סכום או הפרש:

$$|\underline{u}+\underline{v}|^2=(\underline{u}+\underline{v})\cdot(\underline{u}+\underline{v})=|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2,$$

$$|\underline{u}-\underline{v}|^2=|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2.$$

(בשורה הראשונה השתמשנו בחילוף: $\underline{u}\cdot\underline{v}+\underline{v}\cdot\underline{u}=2\,\underline{u}\cdot\underline{v}$.)

שימו לב ש-$|\underline{u}+\underline{v}|$ **אינו** $|\underline{u}|+|\underline{v}|$. הם שווים רק כשהווקטורים באותו כיוון.

אם $\underline{u}\perp\underline{v}$, המכפלה $\underline{u}\cdot\underline{v}$ היא $0$, ומקבלים $|\underline{u}+\underline{v}|^2=|\underline{u}|^2+|\underline{v}|^2$. זהו משפט פיתגורס בצורת וקטורים.

**אורך של קטע.** כדי לחשב אורך של קטע $AB$ כותבים $\overrightarrow{AB}$ כצירוף לינארי של וקטורי בסיס (שיעור 02), ומחשבים $|\overrightarrow{AB}|^2=\overrightarrow{AB}\cdot\overrightarrow{AB}$ בפתיחת סוגריים.

### 5. הזווית מתוך המכפלה

אם $\underline{u}$ ו-$\underline{v}$ אינם וקטור האפס, מהגדרת המכפלה:

$$\cos\alpha=\frac{\underline{u}\cdot\underline{v}}{|\underline{u}|\cdot|\underline{v}|}.$$

(סעיף 12 בתוכנית, עמ' 5: "חישוב זוויות".) בטווח $0^\circ\le\alpha\le180^\circ$ לכל ערך של $\cos\alpha$ יש זווית אחת בלבד. לכן **מספיק לדעת את הקוסינוס כדי לדעת את הזווית.** זו הסיבה שהטווח של הזווית בין וקטורים מוגבל ל-$180^\circ$.

שלוש הערות שימושיות:

- אם $\cos\alpha<0$, הזווית קהה. למשל $\cos\alpha=-\frac12$ נותן $\alpha=120^\circ$ ולא $60^\circ$.
- הערך של $\cos\alpha$ חייב להיות בין $-1$ ל-$1$. אם יצא מחוץ לטווח, יש טעות בחישוב.
- אם $\cos\alpha$ אינו אחד מהערכים שבטבלה, מבטאים את הזווית בעזרת המחשבון, וכותבים את הערך המדויק של הקוסינוס, ואחר כך קירוב.

**בדיקה: משפט הקוסינוסים.** במשולש $ABC$ נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$, כך ש-$\overrightarrow{BC}=\underline{v}-\underline{u}$. אז
$$|BC|^2=|\underline{u}|^2+|\underline{v}|^2-2\,\underline{u}\cdot\underline{v}=|AB|^2+|AC|^2-2\,|AB||AC|\cos A.$$
זה בדיוק משפט הקוסינוסים. אפשר להשתמש בו בשני כיוונים: ממכפלה אל צלע, ומצלעות אל מכפלה (דוגמה 4).

### 6. אסטרטגיה: וקטורי בסיס

בבעיה גאומטרית (במישור או בגוף) כמעט תמיד פועלים כך:

1. בוחרים וקטורי בסיס, בדרך כלל שלושה מקצועות שיוצאים מקודקוד אחד, ($\underline{u}$, $\underline{v}$, $\underline{w}$) או שניים במשולש.
2. רושמים **טבלה**: האורך של כל וקטור בסיס, והמכפלה הסקלרית של כל זוג. זה כל המידע שדרוש.
3. מביעים את הווקטורים שבשאלה כצירופים לינאריים של וקטורי הבסיס (שיעור 02).
4. פותחים סוגריים, מציבים מהטבלה, ומקבלים מספרים: מכפלה, אורך, קוסינוס של זווית.

למשל בתיבה שבה $\underline{u}$, $\underline{v}$, $\underline{w}$ שלושה מקצועות היוצאים מקודקוד, שניים לשניים ניצבים, הטבלה היא: $\underline{u}\cdot\underline{v}=\underline{u}\cdot\underline{w}=\underline{v}\cdot\underline{w}=0$, ו-$\underline{u}\cdot\underline{u}$ וכו' הם ריבועי האורכים.

הגישה הזו אינה דורשת שיעורי צירים. שיעורי הצירים (שיעור 07) יתנו דרך נוספת, ולעתים קצרה יותר, אבל הגישה הוקטורית חיונית כשהנתונים הם אורכים וזוויות ולא קואורדינטות.

### 7. מה למדנו, בקצרה

| רוצים | משתמשים ב- |
|---|---|
| מכפלה סקלרית, כשידועים אורכים וזווית | $\underline{u}\cdot\underline{v}=|\underline{u}||\underline{v}|\cos\alpha$ |
| לבדוק ניצבות | $\underline{u}\cdot\underline{v}=0$ (כששניהם שונים מ-$\underline{0}$) |
| אורך | $|\underline{u}|^2=\underline{u}\cdot\underline{u}$ |
| אורך של סכום או הפרש | $|\underline{u}\pm\underline{v}|^2=|\underline{u}|^2\pm2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2$ |
| זווית | $\cos\alpha=\dfrac{\underline{u}\cdot\underline{v}}{|\underline{u}||\underline{v}|}$ |

---

## דוגמאות פתורות

### דוגמה 1 [מקורית]: מכפלה מתוך אורכים וזווית

נתון $|\underline{u}|=3$ ו-$|\underline{v}|=4$. חשבו את $\underline{u}\cdot\underline{v}$ כשהזווית בין הווקטורים היא: א. $60^\circ$; ב. $120^\circ$; ג. $90^\circ$; ד. $0^\circ$; ה. $180^\circ$; ו. $150^\circ$.

**פתרון.** מציבים בהגדרה $\underline{u}\cdot\underline{v}=3\cdot4\cdot\cos\alpha=12\cos\alpha$.

| $\alpha$ | $\cos\alpha$ | $\underline{u}\cdot\underline{v}$ |
|---|---|---|
| $60^\circ$ | $\frac12$ | $6$ |
| $120^\circ$ | $-\frac12$ | $-6$ |
| $90^\circ$ | $0$ | $0$ |
| $0^\circ$ | $1$ | $12$ |
| $180^\circ$ | $-1$ | $-12$ |
| $150^\circ$ | $-\frac{\sqrt3}{2}$ | $-6\sqrt3$ |

שימו לב: המכפלה הגדולה ביותר האפשרית היא $12$ (אותו כיוון) והקטנה ביותר $-12$ (כיוונים הפוכים). כל ערך אחר הוא בין שני אלה.

### דוגמה 2 [מקורית]: משולש שווה צלעות

$ABC$ משולש שווה צלעות שאורך צלעו $2$. חשבו: א. $\overrightarrow{AB}\cdot\overrightarrow{AC}$; ב. $\overrightarrow{AB}\cdot\overrightarrow{BC}$; ג. $\overrightarrow{AB}\cdot\overrightarrow{CA}$.

**פתרון.** בכל סעיף צריך את הזווית בין שני הווקטורים כשהזנבות יחד.

א. $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$ יוצאים מ-$A$, והזווית ביניהם $60^\circ$:
$$\overrightarrow{AB}\cdot\overrightarrow{AC}=2\cdot2\cdot\cos60^\circ=2.$$

ב. $\overrightarrow{AB}$ ו-$\overrightarrow{BC}$ אינם יוצאים מאותה נקודה. מזיזים את $\overrightarrow{BC}$ כך שיצא מ-$A$ (זנבות יחד): הזווית היא $180^\circ-60^\circ=120^\circ$.
$$\overrightarrow{AB}\cdot\overrightarrow{BC}=2\cdot2\cdot\cos120^\circ=-2.$$

ג. $\overrightarrow{CA}$ מסתיים ב-$A$, ואילו $\overrightarrow{AB}$ מתחיל ב-$A$. מזיזים את $\overrightarrow{CA}$ כך שיתחיל ב-$A$: הוא מצביע בכיוון ההפוך ל-$\overrightarrow{AC}$, והזווית בינו לבין $\overrightarrow{AB}$ היא $180^\circ-60^\circ=120^\circ$.
$$\overrightarrow{AB}\cdot\overrightarrow{CA}=2\cdot2\cdot\cos120^\circ=-2.$$

(אפשר גם: $\overrightarrow{CA}=-\overrightarrow{AC}$, ולפי תכונה 2: $\overrightarrow{AB}\cdot\overrightarrow{CA}=-\overrightarrow{AB}\cdot\overrightarrow{AC}=-2$. אותה תשובה.)

בדיקה נוספת: $\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA}=\underline{0}$. ריבוע האורך שלו הוא $0$, ולפי סעיף 4 הוא שווה ל-$3\cdot4+2\,(\overrightarrow{AB}\cdot\overrightarrow{BC}+\overrightarrow{BC}\cdot\overrightarrow{CA}+\overrightarrow{CA}\cdot\overrightarrow{AB})=12+2\cdot(-6)=0$. הכל מתיישב.

### דוגמה 3 [מקורית]: אורך של סכום והפרש

נתון $|\underline{u}|=3$, $|\underline{v}|=5$, והזווית בין הווקטורים $60^\circ$. חשבו את $|\underline{u}+\underline{v}|$ ואת $|\underline{u}-\underline{v}|$.

**פתרון.** קודם המכפלה: $\underline{u}\cdot\underline{v}=3\cdot5\cdot\cos60^\circ=\frac{15}{2}$.

$$|\underline{u}+\underline{v}|^2=9+2\cdot\frac{15}{2}+25=9+15+25=49,\qquad|\underline{u}+\underline{v}|=7.$$

$$|\underline{u}-\underline{v}|^2=9-15+25=19,\qquad|\underline{u}-\underline{v}|=\sqrt{19}.$$

שימו לב: $|\underline{u}+\underline{v}|=7$ קטן מ-$|\underline{u}|+|\underline{v}|=8$, כצפוי כשהווקטורים אינם באותו כיוון.

### דוגמה 4 [מקורית]: זווית במשולש מתוך הצלעות

במשולש $ABC$: $AB=5$, $AC=8$, $BC=7$. מצאו את $\angle A$.

**פתרון.** נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$. אז $\overrightarrow{BC}=\underline{v}-\underline{u}$, ומסעיף 4:
$$|BC|^2=|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2\ \Rightarrow\ 49=25-2\,\underline{u}\cdot\underline{v}+64.$$
מכאן $2\,\underline{u}\cdot\underline{v}=40$ ו-$\underline{u}\cdot\underline{v}=20$.

הזווית בין $\underline{u}$ ל-$\underline{v}$ היא $\angle A$ (זנבות ב-$A$):
$$\cos A=\frac{20}{5\cdot8}=\frac12\ \Rightarrow\ \angle A=60^\circ.$$

### דוגמה 5 [בגרות]: פירמידה, ביטוי וקטורי ומכפלה סקלרית

**מקור:** קיץ תשפ"ד (2024), מועד ב', שאלון 035572, שאלה 2, סעיף ב.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2024/8/HEB/35572.pdf` (עמ' 3 בקובץ).
הסרטוט שבשאלון מתואר כאן במילים. סעיף א של השאלה מובא בשיעור 02 (תרגיל ב3), וסעיפים ג–ה שייכים לשיעורים 11, 09 ו-13.

נתונה פירמידה $SABCD$ שבסיסה $ABCD$ הוא ריבוע (בסרטוט: הקודקוד $S$ מעל הבסיס). הנקודה $E$ היא מפגש אלכסוני הבסיס, והנקודה $F$ היא אמצע המקצוע $BC$.
נסמן: $\overrightarrow{SE}=\underline{u}$, $\overrightarrow{SF}=\underline{v}$, $\overrightarrow{SB}=\underline{w}$.

(סעיף א: הביעו באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$ את הווקטורים $\overrightarrow{BC}$ ו-$\overrightarrow{DC}$.)

הקטע $SE$ הוא גובה הפירמידה. נתון: $|\underline{u}|=7$.

ב. מצאו את הערך של $\underline{u}\cdot\underline{w}$.

**פתרון.** נכתוב את $\underline{w}=\overrightarrow{SB}$ במסלול דרך $E$:
$$\underline{w}=\overrightarrow{SE}+\overrightarrow{EB}=\underline{u}+\overrightarrow{EB}.$$

$SE$ גובה הפירמידה, כלומר ניצב למישור הבסיס. הקטע $EB$ נמצא במישור הבסיס, ולכן $\overrightarrow{SE}\perp\overrightarrow{EB}$ וכל מכפלה סקלרית ביניהם היא $0$: $\underline{u}\cdot\overrightarrow{EB}=0$.

פותחים סוגריים (תכונת הפילוג):
$$\underline{u}\cdot\underline{w}=\underline{u}\cdot\underline{u}+\underline{u}\cdot\overrightarrow{EB}=|\underline{u}|^2+0=7^2=49.$$

הערה: בפתרון לא השתמשנו בכך שהבסיס ריבוע, וגם לא ב-$\overrightarrow{BA}$ שבהמשך השאלה. אותה תשובה מתקבלת לכל פירמידה שהקודקוד $S$ שלה מעל נקודה $E$ בבסיס, כי הגורם היחיד הוא ש-$\underline{u}$ ניצב ל-$\overrightarrow{EB}$. לכן $\underline{u}\cdot\underline{w}=|\underline{u}|^2$.

### דוגמה 6 [מקורית]: אלכסון תיבה והזווית שלו עם מקצוע

בתיבה $ABCDA'B'C'D'$ אורכי המקצועות היוצאים מ-$A$ הם $AB=2$, $AD=3$, $AA'=6$. חשבו: א. את אורך האלכסון $AC'$; ב. את הזווית בין $AC'$ למקצוע $AB$; ג. את הזווית בין $AC'$ למקצוע $AA'$.

**פתרון.** נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$, $\underline{w}=\overrightarrow{AA'}$. בתיבה שלושת המקצועות ניצבים זה לזה, ולכן $\underline{u}\cdot\underline{v}=\underline{u}\cdot\underline{w}=\underline{v}\cdot\underline{w}=0$. ריבועי האורכים: $4$, $9$, $36$.

א. $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$, ולכן
$$|\overrightarrow{AC'}|^2=4+9+36+2\cdot(0+0+0)=49,\qquad|AC'|=7.$$

ב. $\overrightarrow{AC'}\cdot\underline{u}=\underline{u}\cdot\underline{u}+\underline{v}\cdot\underline{u}+\underline{w}\cdot\underline{u}=4$. אז
$$\cos\alpha=\frac{4}{7\cdot2}=\frac27,\qquad\alpha\approx73.4^\circ.$$

ג. $\overrightarrow{AC'}\cdot\underline{w}=36$. אז
$$\cos\beta=\frac{36}{7\cdot6}=\frac67,\qquad\beta\approx31.0^\circ.$$

בדיקה: גם $\overrightarrow{AC'}\cdot\underline{v}=9$ נותן $\cos=\frac{9}{7\cdot3}=\frac37$, ו-$\left(\frac27\right)^2+\left(\frac37\right)^2+\left(\frac67\right)^2=\frac{4+9+36}{49}=1$. סכום ריבועי הקוסינוסים של שלוש הזוויות שווה $1$ בכל תיבה.

---

## תרגול מדורג

כל התרגילים בחלק זה מסומנים [מקורית], חוץ מתרגיל ג4 שמסומן [מהתוכנית]. פתרונות מפורטים בהמשך. כדאי לנסות לפתור קודם בכוחות עצמכם.

### רמה א: בסיסי

**א1 [מקורית].** נתון $|\underline{u}|=4$ ו-$|\underline{v}|=5$. חשבו את $\underline{u}\cdot\underline{v}$ כשהזווית בין הווקטורים: 1. $60^\circ$; 2. $90^\circ$; 3. $120^\circ$; 4. $0^\circ$; 5. $180^\circ$; 6. חשבו גם את $\underline{u}\cdot\underline{u}$.

**א2 [מקורית].** נתון $|\underline{u}|=6$ ו-$|\underline{v}|=4$. מצאו את הזווית בין הווקטורים כש: 1. $\underline{u}\cdot\underline{v}=12$; 2. $\underline{u}\cdot\underline{v}=-12$; 3. $\underline{u}\cdot\underline{v}=-24$; 4. $\underline{u}\cdot\underline{v}=12\sqrt2$; 5. $\underline{u}\cdot\underline{v}=0$.

**א3 [מקורית].** נתון $|\underline{u}|=3$, $|\underline{v}|=2$ ו-$\underline{u}\cdot\underline{v}=-1$. חשבו: 1. $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})$; 2. $(2\underline{u}-\underline{v})\cdot(\underline{u}+3\underline{v})$; 3. $|\underline{u}+\underline{v}|^2$; 4. את $\cos\alpha$ ואת סוג הזווית $\alpha$ בין $\underline{u}$ ל-$\underline{v}$, והזווית בקירוב.

**א4 [מקורית].** $ABCD$ ריבוע שאורך צלעו $4$. חשבו: 1. $\overrightarrow{AB}\cdot\overrightarrow{AC}$; 2. $\overrightarrow{AB}\cdot\overrightarrow{BC}$; 3. $\overrightarrow{AC}\cdot\overrightarrow{BD}$; 4. $\overrightarrow{AB}\cdot\overrightarrow{CD}$; 5. $\overrightarrow{AD}\cdot\overrightarrow{CB}$.

**א5 [מקורית].** נתון $\underline{u}\perp\underline{v}$, $|\underline{u}|=5$ ו-$|\underline{v}|=12$. חשבו: 1. $|\underline{u}+\underline{v}|$; 2. $|\underline{u}-\underline{v}|$; 3. $|2\underline{u}-\underline{v}|$; 4. $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})$.

### רמה ב: בינוני

**ב1 [מקורית].** נתון $|\underline{u}|=2$, $|\underline{v}|=3$ והזווית בין הווקטורים $60^\circ$.
1. עבור איזה ערך של $k$ מתקיים $(\underline{u}+k\underline{v})\perp(\underline{u}-\underline{v})$?
2. עבור איזה ערך של $k$ מתקיים $(\underline{u}+k\underline{v})\perp\underline{u}$?
3. חשבו את $|\underline{u}+\underline{v}|$.

**ב2 [מקורית].** במשולש $ABC$: $AB=3$, $AC=5$, $BC=7$.
1. חשבו את $\overrightarrow{AB}\cdot\overrightarrow{AC}$.
2. מצאו את $\angle A$.
3. הסבירו, בלי חישוב נוסף, למה הזווית $A$ קהה, על פי הצלעות בלבד.

**ב3 [מקורית].** במקבילית $ABCD$: $AB=4$, $AD=3$ ו-$\angle DAB=60^\circ$. נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$.
1. חשבו את אורך האלכסון $AC$.
2. חשבו את אורך האלכסון $BD$.
3. חשבו את $\overrightarrow{AC}\cdot\overrightarrow{BD}$.
4. מצאו את הזווית בין הווקטורים $\overrightarrow{AC}$ ו-$\overrightarrow{BD}$ (בקירוב), ואת הזווית החדה שבה האלכסונים נחתכים.

**ב4 [מקורית].** בקובייה $ABCDA'B'C'D'$ שאורך מקצועה $1$ חשבו: 1. את הזווית בין האלכסון $AC'$ למקצוע $AB$; 2. את הזווית בין $AC'$ לאלכסון הפאה $AC$; 3. את הזווית בין שני אלכסוני הקובייה $AC'$ ו-$BD'$.

**ב5 [מקורית].** עבודה של כוח קבוע $\overrightarrow{F}$ לאורך העתק $\overrightarrow{d}$ מוגדרת בפיזיקה כ-$W=\overrightarrow{F}\cdot\overrightarrow{d}$. כוח בגודל $50$ ניוטון מזיז גוף במרחק $4$ מטר. חשבו את העבודה (ביחידות ג'אול) כשהזווית בין הכוח להעתק היא: 1. $30^\circ$; 2. $120^\circ$; 3. $90^\circ$.

### רמה ג: ברמת בגרות

**ג1 [מקורית].** $ABCD$ טטראדר משוכלל שאורך מקצועו $2$ (כל ששת המקצועות שווים, וארבע הפאות משולשים שווי צלעות). נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$, $\underline{w}=\overrightarrow{AD}$.
1. חשבו את $\underline{u}\cdot\underline{v}$, $\underline{u}\cdot\underline{w}$, $\underline{v}\cdot\underline{w}$.
2. הוכיחו ש-$AD\perp BC$.
3. הוכיחו ש-$AB\perp CD$ וש-$AC\perp BD$.
4. $M$ אמצע $BC$. חשבו את $|\overrightarrow{AM}|$ ואת הזווית בין $AM$ ל-$AD$.

**ג2 [מקורית].**
1. במקבילית $ABCD$ נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$. הוכיחו שהאלכסונים ניצבים זה לזה אם ורק אם $|\underline{u}|=|\underline{v}|$ (כלומר המקבילית היא מעוין).
2. הוכיחו בעזרת מכפלה סקלרית: זווית היקפית הנשענת על קוטר היא ישרה. (הדרכה: $O$ מרכז המעגל, $A$ ו-$B$ קצות הקוטר, $P$ נקודה על המעגל. בחרו את $O$ כראשית, ורשמו $\overrightarrow{PA}\cdot\overrightarrow{PB}$.)

**ג3 [מקורית].** בתיבה $ABCDA'B'C'D'$: $AB=3$, $AD=4$, $AA'=12$. חשבו:
1. את אורך האלכסון $AC'$;
2. את הזווית בין שני אלכסוני התיבה $AC'$ ו-$BD'$;
3. את הזווית בין $AC'$ לבין המקצוע $AA'$;
4. את הזווית בין $AC'$ לאלכסון הבסיס $AC$.

**ג4 [מהתוכנית].** **מקור:** תוכנית הלימודים, נספח 2, דוגמה 19 ("שאלה ממבחן בגרות קיץ תשע"ו 5 יח"ל"), עמ' 23. הסרטוט שבתוכנית מתואר כאן במילים, והסימון הותאם לסימון של הקורס. סעיף ג(2) של השאלה (נפח הפירמידה המשולשת $AEDC$) אינו מובא כאן. חישוב נפחים שייך לשיעור 13.

בפירמידה $ABCDE$ שבסיסה ריבוע (בסרטוט: הבסיס הוא הריבוע $ABCD$, והקודקוד $E$ מעליו) נתון: $\overrightarrow{AD}\perp\overrightarrow{DE}$, הווקטור $\overrightarrow{AE}$ יוצר זוויות שוות עם הווקטורים $\overrightarrow{AD}$ ו-$\overrightarrow{AB}$, אורך צלע הבסיס הוא $5$.
נסמן: $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AE}=\underline{w}$.

א. מצא את הערך של המכפלה הסקלרית $\underline{w}\cdot\underline{v}$ ושל המכפלה הסקלרית $\underline{w}\cdot\underline{u}$.

הנקודה $H$ נמצאת על המקצוע $EC$ כך ש-$\overrightarrow{EH}=\dfrac25\overrightarrow{EC}$. נתון: $|\overrightarrow{AH}|=2\sqrt{17}$.

ב. מצא את אורך המקצוע $AE$.

ג. (1) הראה כי המשולש $EDC$ הוא ישר-זווית, ומצא את שטחו.

---

## פתרונות מפורטים

### פתרון א1

$\underline{u}\cdot\underline{v}=4\cdot5\cdot\cos\alpha=20\cos\alpha$.

1. $20\cdot\frac12=10$.
2. $20\cdot0=0$.
3. $20\cdot\left(-\frac12\right)=-10$.
4. $20\cdot1=20$.
5. $20\cdot(-1)=-20$.
6. $\underline{u}\cdot\underline{u}=|\underline{u}|^2=16$.

### פתרון א2

$\cos\alpha=\dfrac{\underline{u}\cdot\underline{v}}{6\cdot4}=\dfrac{\underline{u}\cdot\underline{v}}{24}$.

1. $\cos\alpha=\frac{12}{24}=\frac12$, $\alpha=60^\circ$.
2. $\cos\alpha=-\frac12$, $\alpha=120^\circ$.
3. $\cos\alpha=-1$, $\alpha=180^\circ$ (הווקטורים בכיוונים הפוכים).
4. $\cos\alpha=\frac{12\sqrt2}{24}=\frac{\sqrt2}{2}$, $\alpha=45^\circ$.
5. $\cos\alpha=0$, $\alpha=90^\circ$.

### פתרון א3

1. $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=|\underline{u}|^2-|\underline{v}|^2=9-4=5$.
2. פותחים: $2\underline{u}\cdot\underline{u}+6\,\underline{u}\cdot\underline{v}-\underline{v}\cdot\underline{u}-3\,\underline{v}\cdot\underline{v}=18+6(-1)-(-1)-3\cdot4=18-6+1-12=1$.
3. $|\underline{u}+\underline{v}|^2=9+2(-1)+4=11$.
4. $\cos\alpha=\dfrac{-1}{3\cdot2}=-\dfrac16$. הקוסינוס שלילי, ולכן הזווית קהה: $\alpha\approx99.6^\circ$.

### פתרון א4

האלכסון $AC=4\sqrt2$, והוא יוצר זווית $45^\circ$ עם הצלעות $AB$ ו-$AD$.

1. $\overrightarrow{AB}\cdot\overrightarrow{AC}=4\cdot4\sqrt2\cdot\cos45^\circ=4\cdot4\sqrt2\cdot\frac{\sqrt2}{2}=16$.
2. $\overrightarrow{AB}\perp\overrightarrow{BC}$ (זווית ישרה בין הצלעות): המכפלה $0$.
3. אלכסוני ריבוע ניצבים זה לזה: $\overrightarrow{AC}\cdot\overrightarrow{BD}=0$.
4. $\overrightarrow{CD}=-\overrightarrow{AB}$, בכיוון הפוך. $\overrightarrow{AB}\cdot\overrightarrow{CD}=4\cdot4\cdot\cos180^\circ=-16$.
5. $\overrightarrow{CB}=-\overrightarrow{AD}$, ולכן $\overrightarrow{AD}\cdot\overrightarrow{CB}=-|\overrightarrow{AD}|^2=-16$.

### פתרון א5

המכפלה $\underline{u}\cdot\underline{v}=0$.

1. $|\underline{u}+\underline{v}|^2=25+0+144=169$, ולכן $|\underline{u}+\underline{v}|=13$.
2. $|\underline{u}-\underline{v}|^2=25-0+144=169$, ולכן $13$. (כמו אלכסוני מלבן.)
3. $|2\underline{u}-\underline{v}|^2=4\cdot25-0+144=244=4\cdot61$, ולכן $|2\underline{u}-\underline{v}|=2\sqrt{61}$.
4. $(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})=25-144=-119$.

### פתרון ב1

הנתונים: $\underline{u}\cdot\underline{v}=2\cdot3\cdot\cos60^\circ=3$, $\underline{u}\cdot\underline{u}=4$, $\underline{v}\cdot\underline{v}=9$.

1. תנאי הניצבות: $(\underline{u}+k\underline{v})\cdot(\underline{u}-\underline{v})=0$. פותחים:
$$\underline{u}\cdot\underline{u}-\underline{u}\cdot\underline{v}+k\,\underline{v}\cdot\underline{u}-k\,\underline{v}\cdot\underline{v}=4-3+3k-9k=1-6k=0\ \Rightarrow\ k=\tfrac16.$$
2. $(\underline{u}+k\underline{v})\cdot\underline{u}=4+3k=0\ \Rightarrow\ k=-\tfrac43$.
3. $|\underline{u}+\underline{v}|^2=4+2\cdot3+9=19$, ולכן $|\underline{u}+\underline{v}|=\sqrt{19}$.

### פתרון ב2

1. נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$. מ-$|BC|^2=|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2$: $49=9-2\,\underline{u}\cdot\underline{v}+25$, ולכן $\underline{u}\cdot\underline{v}=-\frac{15}{2}$.
2. $\cos A=\dfrac{-15/2}{3\cdot5}=-\dfrac12$, ולכן $\angle A=120^\circ$.
3. $BC^2=49$ גדול מ-$AB^2+AC^2=9+25=34$. כשמרובע הצלע הנגדית גדול מסכום ריבועי שתי הצלעות האחרות, הזווית קהה. זה נובע מהנוסחה $BC^2=AB^2+AC^2-2\,\underline{u}\cdot\underline{v}$: כשהאגף השמאלי גדול מ-$AB^2+AC^2$, המכפלה $\underline{u}\cdot\underline{v}$ שלילית.

### פתרון ב3

המכפלה: $\underline{u}\cdot\underline{v}=4\cdot3\cdot\cos60^\circ=6$. $\underline{u}\cdot\underline{u}=16$, $\underline{v}\cdot\underline{v}=9$.

1. $\overrightarrow{AC}=\underline{u}+\underline{v}$, ולכן $|AC|^2=16+12+9=37$ ו-$|AC|=\sqrt{37}$.
2. $\overrightarrow{BD}=\underline{v}-\underline{u}$, ולכן $|BD|^2=9-12+16=13$ ו-$|BD|=\sqrt{13}$.
3. $\overrightarrow{AC}\cdot\overrightarrow{BD}=(\underline{u}+\underline{v})\cdot(\underline{v}-\underline{u})=|\underline{v}|^2-|\underline{u}|^2=9-16=-7$.
4. $\cos\varphi=\dfrac{-7}{\sqrt{37}\cdot\sqrt{13}}=-\dfrac{7}{\sqrt{481}}\approx-0.319$. הזווית בין הווקטורים היא $\varphi\approx108.6^\circ$ (קהה). שני האלכסונים נחתכים בשתי זוויות, $108.6^\circ$ ו-$71.4^\circ$ (משלימות ל-$180^\circ$), והזווית החדה ביניהם $\approx71.4^\circ$.

### פתרון ב4

נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$, $\underline{w}=\overrightarrow{AA'}$, שלושתם באורך $1$ ושניים לשניים ניצבים. $\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$, ו-$|AC'|^2=3$, ולכן $|AC'|=\sqrt3$.

1. $\overrightarrow{AC'}\cdot\underline{u}=1$, ולכן $\cos\alpha=\dfrac{1}{\sqrt3\cdot1}=\dfrac{1}{\sqrt3}$, $\alpha\approx54.7^\circ$.
2. $\overrightarrow{AC}=\underline{u}+\underline{v}$, $|AC|=\sqrt2$. $\overrightarrow{AC'}\cdot\overrightarrow{AC}=1+1=2$. אז $\cos\beta=\dfrac{2}{\sqrt3\cdot\sqrt2}=\dfrac{\sqrt6}{3}$, $\beta\approx35.3^\circ$.
3. $\overrightarrow{BD'}=\overrightarrow{BA}+\overrightarrow{AD'}=-\underline{u}+\underline{v}+\underline{w}$, ו-$|BD'|=\sqrt3$. $\overrightarrow{AC'}\cdot\overrightarrow{BD'}=-1+1+1=1$. אז $\cos\gamma=\dfrac{1}{3}$, $\gamma\approx70.5^\circ$.

### פתרון ב5

$W=\overrightarrow{F}\cdot\overrightarrow{d}=|\overrightarrow{F}||\overrightarrow{d}|\cos\alpha=200\cos\alpha$.

1. $200\cdot\frac{\sqrt3}{2}=100\sqrt3\approx173.2$ ג'אול.
2. $200\cdot\left(-\frac12\right)=-100$ ג'אול. עבודה שלילית: הכוח פועל בכיוון מנוגד (בחלקו) להעתק.
3. $0$: כוח ניצב להעתק אינו מבצע עבודה.

### פתרון ג1

אורכי הווקטורים $2$. הזווית בין כל שני מקצועות היוצאים מאותו קודקוד היא $60^\circ$ (פאה משולש שווה צלעות).

1. $\underline{u}\cdot\underline{v}=\underline{u}\cdot\underline{w}=\underline{v}\cdot\underline{w}=2\cdot2\cdot\frac12=2$.
2. $\overrightarrow{BC}=\underline{v}-\underline{u}$. אז
$$\overrightarrow{AD}\cdot\overrightarrow{BC}=\underline{w}\cdot(\underline{v}-\underline{u})=\underline{w}\cdot\underline{v}-\underline{w}\cdot\underline{u}=2-2=0.$$
המכפלה $0$ והווקטורים שונים מאפס, ולכן $AD\perp BC$.
3. $\overrightarrow{CD}=\underline{w}-\underline{v}$: $\underline{u}\cdot(\underline{w}-\underline{v})=2-2=0$, ולכן $AB\perp CD$. $\overrightarrow{BD}=\underline{w}-\underline{u}$: $\underline{v}\cdot(\underline{w}-\underline{u})=2-2=0$, ולכן $AC\perp BD$.
4. $\overrightarrow{AM}=\frac12\underline{u}+\frac12\underline{v}$. אז
$$|\overrightarrow{AM}|^2=\tfrac14\cdot4+2\cdot\tfrac14\cdot2+\tfrac14\cdot4=1+1+1=3,\qquad|AM|=\sqrt3.$$
(בדיקה: גובה במשולש שווה צלעות בצלע $2$ הוא $\sqrt3$.) $\overrightarrow{AM}\cdot\overrightarrow{AD}=\frac12\cdot2+\frac12\cdot2=2$. אז
$$\cos\alpha=\frac{2}{\sqrt3\cdot2}=\frac{1}{\sqrt3},\qquad\alpha\approx54.7^\circ.$$

### פתרון ג2

1. $\overrightarrow{AC}=\underline{u}+\underline{v}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. אז
$$\overrightarrow{AC}\cdot\overrightarrow{BD}=|\underline{v}|^2-|\underline{u}|^2.$$
האלכסונים אינם וקטור האפס (במקבילית אמיתית). לכן הם ניצבים אם ורק אם המכפלה $0$, כלומר $|\underline{v}|^2=|\underline{u}|^2$, כלומר $|\underline{u}|=|\underline{v}|$ (אורכים חיוביים). מקבילית שכל שתי צלעות סמוכות בה שוות היא מעוין. $\blacksquare$

2. נבחר את $O$ כראשית: $\underline{a}=\overrightarrow{OA}$, $\overrightarrow{OB}=-\underline{a}$ ($O$ אמצע הקוטר), $\underline{p}=\overrightarrow{OP}$. הרדיוס $r$, ולכן $|\underline{a}|=|\underline{p}|=r$.
$$\overrightarrow{PA}=\underline{a}-\underline{p},\qquad\overrightarrow{PB}=-\underline{a}-\underline{p}.$$
$$\overrightarrow{PA}\cdot\overrightarrow{PB}=(\underline{a}-\underline{p})\cdot(-\underline{a}-\underline{p})=-|\underline{a}|^2+|\underline{p}|^2=-r^2+r^2=0.$$
(פתחנו סוגריים: $-\underline{a}\cdot\underline{a}-\underline{a}\cdot\underline{p}+\underline{p}\cdot\underline{a}+\underline{p}\cdot\underline{p}$, והאיברים האמצעיים מתבטלים בעזרת החילוף.) אם $P$ אינה $A$ או $B$, שני הווקטורים שונים מאפס, ולכן $PA\perp PB$ והזווית $\angle APB=90^\circ$. $\blacksquare$

### פתרון ג3

נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$, $\underline{w}=\overrightarrow{AA'}$, שלושתם ניצבים זה לזה, עם ריבועי אורך $9$, $16$, $144$.

1. $|AC'|^2=9+16+144=169$, ולכן $|AC'|=13$.
2. $\overrightarrow{BD'}=-\underline{u}+\underline{v}+\underline{w}$, ו-$|BD'|^2=9+16+144=169$ (אורך $13$ גם כן). $\overrightarrow{AC'}\cdot\overrightarrow{BD'}=-9+16+144=151$. אז
$$\cos\gamma=\frac{151}{13\cdot13}=\frac{151}{169},\qquad\gamma\approx26.7^\circ.$$
3. $\overrightarrow{AC'}\cdot\underline{w}=144$. אז $\cos\beta=\dfrac{144}{13\cdot12}=\dfrac{12}{13}$, $\beta\approx22.6^\circ$.
4. $\overrightarrow{AC}=\underline{u}+\underline{v}$, $|AC|^2=25$, $|AC|=5$. $\overrightarrow{AC'}\cdot\overrightarrow{AC}=9+16=25$. אז $\cos\delta=\dfrac{25}{13\cdot5}=\dfrac{5}{13}$, $\delta\approx67.4^\circ$.

### פתרון ג4

הבסיס ריבוע שצלעו $5$, ולכן $|\underline{u}|=|\underline{v}|=5$ ו-$\underline{u}\cdot\underline{v}=0$.

**א.** $\overrightarrow{DE}=\overrightarrow{AE}-\overrightarrow{AD}=\underline{w}-\underline{v}$. נתון $\overrightarrow{AD}\perp\overrightarrow{DE}$, ולכן
$$\underline{v}\cdot(\underline{w}-\underline{v})=0\ \Rightarrow\ \underline{w}\cdot\underline{v}=|\underline{v}|^2=25.$$
נסמן ב-$\alpha$ את הזווית ש-$\underline{w}$ יוצר עם $\underline{v}$ ועם $\underline{u}$ (הזוויות שוות לפי הנתון). מכיוון ש-$|\underline{u}|=|\underline{v}|$:
$$\underline{w}\cdot\underline{u}=|\underline{w}||\underline{u}|\cos\alpha=|\underline{w}||\underline{v}|\cos\alpha=\underline{w}\cdot\underline{v}=25.$$

**ב.** $\overrightarrow{EC}=\overrightarrow{AC}-\overrightarrow{AE}=\underline{u}+\underline{v}-\underline{w}$, ולכן
$$\overrightarrow{AH}=\underline{w}+\frac25(\underline{u}+\underline{v}-\underline{w})=\frac35\underline{w}+\frac25\underline{u}+\frac25\underline{v}.$$
נחשב את ריבוע האורך, עם $\underline{w}\cdot\underline{u}=\underline{w}\cdot\underline{v}=25$ ו-$\underline{u}\cdot\underline{v}=0$:
$$|\overrightarrow{AH}|^2=\frac{9}{25}|\underline{w}|^2+\frac{4}{25}\cdot25+\frac{4}{25}\cdot25+2\cdot\frac{6}{25}\cdot25+2\cdot\frac{6}{25}\cdot25=\frac{9}{25}|\underline{w}|^2+32.$$
נתון $|\overrightarrow{AH}|^2=(2\sqrt{17})^2=68$, ולכן $\dfrac{9}{25}|\underline{w}|^2=36$, $|\underline{w}|^2=100$, ואורך המקצוע $AE$ הוא $10$.

**ג(1).** $\overrightarrow{CE}=\underline{w}-\underline{u}-\underline{v}$ ו-$\overrightarrow{CD}=-\underline{u}$. אז
$$\overrightarrow{CE}\cdot\overrightarrow{CD}=-\underline{w}\cdot\underline{u}+|\underline{u}|^2+\underline{v}\cdot\underline{u}=-25+25+0=0.$$
שני הווקטורים שונים מאפס, ולכן $CE\perp CD$: המשולש $EDC$ ישר-זווית, והזווית הישרה היא בקודקוד $C$.
$$|\overrightarrow{CE}|^2=|\underline{w}|^2+|\underline{u}|^2+|\underline{v}|^2-2\underline{w}\cdot\underline{u}-2\underline{w}\cdot\underline{v}+2\underline{u}\cdot\underline{v}=100+25+25-50-50+0=50,$$
ולכן $|CE|=5\sqrt2$. שטח המשולש:
$$S_{EDC}=\frac12\cdot|CD|\cdot|CE|=\frac12\cdot5\cdot5\sqrt2=\frac{25\sqrt2}{2}\approx17.7.$$

---

## טעויות נפוצות

1. **למדוד זווית בין וקטורים כשהזנבות לא יחד.** הזווית בין $\overrightarrow{AB}$ ל-$\overrightarrow{BC}$ במשולש אינה הזווית הפנימית ב-$B$ אלא המשלימה שלה ל-$180^\circ$ (דוגמה 2 סעיף ב). מזיזים וקטור כך שהזנבות יחד.
2. **לחשוב שהמכפלה הסקלרית היא וקטור.** התוצאה היא מספר. לא כותבים עליה חץ או קו תחתון.
3. **להסיק $\underline{u}=\underline{0}$ או $\underline{v}=\underline{0}$ מ-$\underline{u}\cdot\underline{v}=0$.** מכפלה סקלרית יכולה להיות $0$ גם בין וקטורים שונים מאפס: כשהם ניצבים.
4. **לכתוב $(\underline{u}\cdot\underline{v})\cdot\underline{w}$ כאילו הוא מכפלה סקלרית.** $\underline{u}\cdot\underline{v}$ הוא מספר, ומספר כפול וקטור הוא כפל בסקלר, ותוצאתו וקטור. אין כאן "מכפלה משולשת".
5. **$|\underline{u}+\underline{v}|=|\underline{u}|+|\underline{v}|$.** נכון רק כשהווקטורים באותו כיוון. בדרך כלל צריך $|\underline{u}+\underline{v}|^2=|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2$.
6. **לצמצם מכפלות:** מ-$\underline{u}\cdot\underline{v}=\underline{u}\cdot\underline{w}$ מסיקים רק $\underline{u}\cdot(\underline{v}-\underline{w})=0$, כלומר $\underline{u}\perp(\underline{v}-\underline{w})$ (או שאחד מהם $\underline{0}$). אי אפשר להסיק $\underline{v}=\underline{w}$.
7. **לשכוח ש-$\underline{u}\cdot\underline{u}=|\underline{u}|^2$ ולא $|\underline{u}|$.** מכפלה של וקטור בעצמו היא ריבוע האורך.
8. **קוסינוס שלילי: לבחור זווית חדה.** מ-$\cos\alpha=-\frac12$ מקבלים $\alpha=120^\circ$, לא $60^\circ$. סימן המכפלה קובע אם הזווית חדה או קהה.
9. **לכתוב $\underline{u}\underline{v}$ בלי הנקודה.** הסימן $\cdot$ הוא חלק מהסימון של המכפלה הסקלרית, וחסרונו משנה את המשמעות.
10. **לפתוח $(\underline{u}-\underline{v})^2$ כ-$|\underline{u}|^2-|\underline{v}|^2$.** הנכון: $|\underline{u}|^2-2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2$. האיבר האמצעי לא נעלם (הוא נעלם רק ב-$(\underline{u}+\underline{v})\cdot(\underline{u}-\underline{v})$).

---

## מבדק הבנה

**1.** נתון $|\underline{u}|=3$, $|\underline{v}|=2$ והזווית ביניהם $150^\circ$. חשבו את $\underline{u}\cdot\underline{v}$.

<details>
<summary>תשובה</summary>

$3\cdot2\cdot\cos150^\circ=6\cdot\left(-\frac{\sqrt3}{2}\right)=-3\sqrt3$.

</details>

**2.** נתון $|\underline{u}|=2$, $|\underline{v}|=5$ ו-$\underline{u}\cdot\underline{v}=-4$. האם הזווית בין הווקטורים חדה או קהה? מה הקוסינוס שלה?

<details>
<summary>תשובה</summary>

$\cos\alpha=\frac{-4}{10}=-\frac25$. הקוסינוס שלילי, ולכן הזווית קהה.

</details>

**3.** האם הווקטורים $\underline{u}$ ו-$\underline{v}$ ניצבים אם $\underline{u}\cdot\underline{v}=0$? הסבירו.

<details>
<summary>תשובה</summary>

כן, בתנאי ששניהם שונים מווקטור האפס. אז $\cos\alpha=0$, כלומר $\alpha=90^\circ$. אם אחד מהם הוא $\underline{0}$ המכפלה $0$ בלי שיש זווית.

</details>

**4.** מצאו את הזווית בין שני וקטורים שהקוסינוס שלה $-\frac12$.

<details>
<summary>תשובה</summary>

$120^\circ$. (בטווח $0^\circ$ עד $180^\circ$ זו הזווית היחידה.)

</details>

**5.** פתחו סוגריים וכתבו את $(\underline{u}+\underline{v})\cdot(\underline{u}+\underline{v})$ באמצעות $|\underline{u}|$, $|\underline{v}|$ ו-$\underline{u}\cdot\underline{v}$.

<details>
<summary>תשובה</summary>

$|\underline{u}|^2+2\,\underline{u}\cdot\underline{v}+|\underline{v}|^2$. (מהחילוף, $\underline{u}\cdot\underline{v}+\underline{v}\cdot\underline{u}=2\,\underline{u}\cdot\underline{v}$.)

</details>

**6.** $ABC$ משולש שווה צלעות שאורך צלעו $3$. מהו $\overrightarrow{AB}\cdot\overrightarrow{BC}$?

<details>
<summary>תשובה</summary>

הזווית בין $\overrightarrow{AB}$ ל-$\overrightarrow{BC}$ (זנבות יחד) היא $120^\circ$. המכפלה: $3\cdot3\cdot\left(-\frac12\right)=-\frac92$.

</details>

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"ב – חמש יח"ל", משרד החינוך. פרק הווקטורים, סעיף 11 (עמ' 4) וסעיף 12 (עמ' 5), לפי המספרים המודפסים בתחתית העמוד. סעיף 11 מגדיר את המכפלה הסקלרית של שני וקטורים גאומטריים כפעולה שתוצאתה מספר, לפי $|\underline{u}||\underline{v}|\cos\alpha$, ומציין שהסימן בצד שמאל הוא פעולה בין וקטורים ובצד ימין פעולה בין מספרים. סעיף 12 עוסק ב"שימושים של מכפלה סקלארית בפתרון בעיות תוך חישוב זוויות ואורכים". התוכנית כותבת "סקלארית"; בקורס כותבים "סקלרית". הידע המקדים בטריגונומטריה (מפת הקורס 0.3.1): עמ' 5 סעיף 16 ועמ' 13 סעיף 7. ההסברים, הסדר, ההוכחות והדוגמאות הם של הקורס.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיפים 1.3.1 ו-1.3.2 ושורת שיעור 05 בסעיף ג'; רשימת השאלונים והכתובות בסעיף ה'.
- **שאלון בגרות שצוטט** (שאלון 035572, אתר משרד החינוך). הובא רק הסעיף שמתאים לשיעור:
  - קיץ תשפ"ד (2024), מועד ב', שאלה 2 סעיף ב (דוגמה 5): `https://meyda.education.gov.il/sheeloney_bagrut/2024/8/HEB/35572.pdf`
- **על הציטוט:** נוסח השאלה הועתק מקובץ השאלון. הסרטוט אינו מובא, ובמקומו יש תיאור במילים. סימון הווקטורים הותאם לסימון של הקורס ($\overrightarrow{AB}$, $\underline{u}$), שהוא גם הסימן שבשאלונים. סעיף א של השאלה הוא תרגיל ב3 בשיעור 02, וסעיפים ג–ה שייכים לשיעורים אחרים (ראו דוגמה 5).
- **שאלה 2 בחורף תשפ"ה (2025)** (|u+v|=|u−v|) מופיעה במפת הקורס בשיעור 06, ולכן אינה מובאת כאן.
- **תרגיל מהתוכנית:** תרגיל ג4 הוא דוגמה 19 בנספח 2 לתוכנית (עמ' 23), שהתוכנית מציגה כשאלה ממבחן בגרות קיץ תשע"ו, 5 יח"ל. הדוגמה מובאת בקובץ התוכנית כתמונה. הנוסח הועתק ממנה, הסרטוט מתואר במילים, וסעיף ג(2) (נפח) לא הובא. הפתרון נכתב עבור הקורס.
- **שאר התרגילים שאינם בגרות** (מסומנים [מקורית]) נכתבו עבור הקורס.
- **פתרונות:** כל הפתרונות נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/05-dot-product.py`). לא נמצאו פתרונות רשמיים לשאלונים (ראו מפת הקורס), ולכן הפתרון לתרגיל הבגרות אינו פתרון רשמי.

**הערות ⚠ על התוכנית**

- ⚠ התוכנית (סעיף 11, עמ' 4) מגדירה את המכפלה הסקלרית, אבל אינה מגדירה "הזווית בין שני וקטורים" (זנבות משותפים, טווח $0^\circ$ עד $180^\circ$), ואינה מפרטת את תכונות המכפלה (חילוף, פילוג, כפל בסקלר) ולא את המקרה של וקטור האפס. ההגדרה של הזווית, ההוכחות והסכמה $\underline{0}\cdot\underline{v}=0$ הן של הקורס.
- ⚠ מפת הקורס (0.3.1) מציינת שהתוכנית אינה אומרת אילו זהויות טריגונומטריות נדרשות. בשיעור הזה נדרשים רק ערכי $\cos$ בזוויות הנפוצות והזהות $\cos(180^\circ-\alpha)=-\cos\alpha$.
- ⚠ תרגיל ב5 (עבודה של כוח $W=\overrightarrow{F}\cdot\overrightarrow{d}$) מביא שימוש פיזיקלי של המכפלה הסקלרית. התוכנית אינה מפרטת אילו שימושים פיזיקליים נדרשים בסעיף 11. הוא כאן בחירה של הקורס, והנוסחה היא ידע פיזיקלי מקובל.
