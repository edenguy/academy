# שיעור 01: מהו וקטור: גודל, כיוון ופעולות

| | |
|---|---|
| **מספר השיעור** | 01 (`01-vectors-intro`) |
| **נושא** | וקטורים, פרק "מבוא ותכונות בסיסיות" |
| **סעיפי התוכנית** | סעיפים 1–3 בפרק הווקטורים: עמ' 3 בתוכנית (סעיף 3 ממשיך לראש עמ' 4). במפת הקורס: 1.1.1–1.1.4 |
| **ידע מקדים** | אין שיעור קודם בקורס. נדרש מהשנים הקודמות: מקבילית ותכונותיה, משולש שווה צלעות, משפט פיתגורס, סינוס, קוסינוס וטנגנס במשולש ישר זווית |
| **זמן משוער** | כ-90 דקות: כ-40 דקות קריאה ודוגמאות, כ-50 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

---

## מטרות

בסוף השיעור תדעו:

1. להסביר מהו גודל וקטורי, ובמה הוא שונה מגודל סקלרי.
2. לסמן וקטור כקטע מכוון, ולזהות מתי שני וקטורים שווים.
3. לחבר ולחסר וקטורים ולכפול וקטור בסקלר, בציור ובכתיב אלגברי.
4. להשתמש בחוקי החיבור והכפל בסקלר כדי לפשט ביטויים ולפתור משוואות וקטוריות פשוטות.
5. להביע וקטור בצורה או בגוף בעזרת וקטורים נתונים ("ללכת במסלול").
6. לחבר העתקים, מהירויות וכוחות, ולזהות שיווי משקל של כוחות.

---

## ידע מקדים

זהו השיעור הראשון בנושא הווקטורים, ואין שיעור קודם שצריך לקרוא לפניו.

מהשנים הקודמות נשתמש בעובדות האלה:

- **מקבילית:** צלעות נגדיות מקבילות ושוות באורכן, והאלכסונים חוצים זה את זה.
- **משולש שווה צלעות:** כל הזוויות הן $60^\circ$.
- **משפט פיתגורס** במשולש ישר זווית.
- **טריגונומטריה במשולש ישר זווית:** אם היתר הוא $c$ וזווית חדה היא $\alpha$, הניצב שליד הזווית הוא $c\cos\alpha$ והניצב שמולה הוא $c\sin\alpha$.

---

## הסבר מלא

### 1. למה צריך וקטורים

יש גדלים שמספר אחד מתאר אותם לגמרי: טמפרטורה של $25^\circ$, מסה של $3$ ק"ג, זמן של $10$ שניות. גודל כזה נקרא **גודל סקלרי**, והמספר עצמו נקרא **סקלר**. בקורס הזה סקלר הוא תמיד מספר ממשי.

יש גדלים שמספר אחד אינו מספיק להם. "הלכתי $5$ ק"מ" לא אומר איפה אני עכשיו. צריך לדעת גם **לאיזה כיוון**. גודל שיש לו גם **גודל** וגם **כיוון** נקרא **גודל וקטורי**. שלוש דוגמאות שילוו אותנו:

- **העתק:** המעבר מנקודה לנקודה. יש לו אורך (כמה רחוק) וכיוון (לאן).
- **מהירות:** כמה מהר ולאיזה כיוון.
- **כוח:** באיזו עוצמה מושכים או דוחפים, ולאיזה כיוון.

כשכמה כוחות פועלים על גוף והגוף אינו מאיץ, אומרים שהכוחות נמצאים ב**שיווי משקל**. נראה בהמשך שזה קורה בדיוק כשסכום הכוחות הוא וקטור האפס.

הווקטורים משמשים גם מחוץ לפיזיקה. התוכנית מביאה דוגמה מכימיה: קוטביות של מולקולה נקבעת כסכום וקטורי של הקוטביות של הקשרים שבה. נפגוש אותה בתרגיל ג3.

### 2. הווקטור הגאומטרי: קטע מכוון

**הגדרה.** וקטור גאומטרי הוא **קטע מכוון**: קטע שקבענו בו איזה קצה הוא ההתחלה ואיזה קצה הוא הסוף. הקטע יכול להיות במישור או במרחב.

- נקודת ההתחלה נקראת **זנב**, ונקודת הסוף נקראת **ראש**. בציור מסמנים חץ בראש.
- וקטור שזנבו בנקודה $A$ וראשו בנקודה $B$ מסומן $\overrightarrow{AB}$. האות הראשונה היא תמיד הזנב.
- אפשר לתת לווקטור גם שם של אות אחת עם קו מתחתיה: $\underline{u}$, $\underline{v}$, $\underline{w}$. כותבים למשל $\overrightarrow{AB}=\underline{u}$.
- **הגודל** (או האורך) של הווקטור הוא אורך הקטע. מסמנים $|\overrightarrow{AB}|$ או $|\underline{u}|$. הגודל הוא מספר, והוא אינו שלילי.

שימו לב להבדל: $\overrightarrow{AB}$ הוא וקטור, ואילו $|\overrightarrow{AB}|$ הוא מספר. הקו שמתחת לאות אומר "זה וקטור". בלי הקו, $u$ הוא סתם מספר.

### 3. שוויון וקטורים

**הגדרה.** שני וקטורים **שווים** אם יש להם אותו גודל ואותו כיוון.

"אותו כיוון" פירושו שהקטעים מקבילים (או מונחים על אותו ישר) והחצים מצביעים לאותו צד.

מה ש**לא** מופיע בהגדרה חשוב לא פחות: המקום. וקטור אינו "יודע" איפה הוא מצויר. אם מזיזים קטע מכוון בלי לסובב אותו ובלי לשנות את אורכו, מתקבל אותו וקטור. לכן מותר לנו להעתיק וקטור לכל מקום שנוח לנו.

**מבחן המקבילית.** נניח ש-$A$, $B$, $C$, $D$ הן ארבע נקודות שאינן על ישר אחד. אז

$$\overrightarrow{AB}=\overrightarrow{DC}\quad\Longleftrightarrow\quad ABCD \text{ מקבילית}.$$

הסבר: $\overrightarrow{AB}=\overrightarrow{DC}$ אומר שהצלעות $AB$ ו-$DC$ מקבילות, שוות באורכן ומכוונות לאותו צד. מרובע שיש בו זוג צלעות נגדיות מקבילות ושוות הוא מקבילית. ולהפך, במקבילית $ABCD$ הצלעות $AB$ ו-$DC$ מקבילות ושוות, והן מכוונות לאותו צד.

היזהרו בסדר האותיות: במקבילית $ABCD$ מתקיים $\overrightarrow{AB}=\overrightarrow{DC}$, ולא $\overrightarrow{AB}=\overrightarrow{CD}$. הווקטור $\overrightarrow{CD}$ מצביע לצד ההפוך.

### 4. חיבור וקטורים

חשבו על העתקים. אם הולכים מ-$A$ ל-$B$ ואחר כך מ-$B$ ל-$C$, התוצאה הכוללת היא מעבר מ-$A$ ל-$C$.

**כלל המשולש.** לכל שלוש נקודות $A$, $B$, $C$:

$$\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}.$$

כדי לחבר שני וקטורים כלשהם $\underline{u}$ ו-$\underline{v}$: מציירים את $\underline{u}$, מעתיקים את $\underline{v}$ כך שזנבו יהיה בראש של $\underline{u}$, והסכום $\underline{u}+\underline{v}$ הוא הווקטור מהזנב של $\underline{u}$ אל הראש של $\underline{v}$. ראש לזנב.

דרך לזכור את כלל המשולש: האות האמצעית "מצטמצמת". ב-$\overrightarrow{AB}+\overrightarrow{BC}$ האות $B$ מופיעה בסוף הראשון ובתחילת השני, ונשאר $\overrightarrow{AC}$.

**כלל המקבילית.** אם מציירים את $\underline{u}$ ואת $\underline{v}$ מאותה נקודה ומשלימים למקבילית, הסכום $\underline{u}+\underline{v}$ הוא האלכסון שיוצא מאותה נקודה.

זה אותו כלל בלבוש אחר: במקבילית $ABCD$ עם $\overrightarrow{AB}=\underline{u}$ ו-$\overrightarrow{AD}=\underline{v}$ מתקיים $\overrightarrow{BC}=\overrightarrow{AD}=\underline{v}$, ולכן $\underline{u}+\underline{v}=\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$.

**כלל המצולע.** אפשר להמשיך כך עם כמה וקטורים שרוצים:

$$\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}=\overrightarrow{AD}.$$

הסכום תלוי רק בנקודת ההתחלה ובנקודת הסיום, ולא בדרך.

**אזהרה.** גדלים של וקטורים אינם מתחברים כמו הווקטורים עצמם. באופן כללי $|\underline{u}+\underline{v}|$ **אינו** שווה ל-$|\underline{u}|+|\underline{v}|$. במשולש, צלע אחת קצרה מסכום שתי האחרות. השוויון מתקיים רק כשלשני הווקטורים אותו כיוון (או כשאחד מהם הוא וקטור האפס).

### 5. וקטור האפס, וקטור נגדי וחיסור

**וקטור האפס.** מה קורה כשהזנב והראש הם אותה נקודה? מתקבל "קטע" שאורכו $0$. זהו **וקטור האפס**:

$$\overrightarrow{AA}=\underline{0}.$$

גודלו $0$ ואין לו כיוון. הוא וקטור ולא המספר $0$, ולכן כותבים אותו עם קו.

**וקטור נגדי.** הווקטור $\overrightarrow{BA}$ הוא אותו קטע כמו $\overrightarrow{AB}$, בכיוון הפוך. לפי כלל המשולש:

$$\overrightarrow{AB}+\overrightarrow{BA}=\overrightarrow{AA}=\underline{0}.$$

לכן $\overrightarrow{BA}$ נקרא הווקטור **הנגדי** ל-$\overrightarrow{AB}$, וכותבים $\overrightarrow{BA}=-\overrightarrow{AB}$. באופן כללי, $-\underline{u}$ הוא הווקטור שגודלו כגודל $\underline{u}$ וכיוונו הפוך.

**חיסור.** לחסר וקטור פירושו לחבר את הנגדי לו:

$$\underline{u}-\underline{v}=\underline{u}+(-\underline{v}).$$

**כלל שימושי מאוד.** לכל שלוש נקודות $A$, $B$, $C$:

$$\overrightarrow{AB}-\overrightarrow{AC}=\overrightarrow{CB}.$$

הוכחה: $\overrightarrow{AB}-\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{CA}=\overrightarrow{CA}+\overrightarrow{AB}=\overrightarrow{CB}$.

במילים: כששני וקטורים יוצאים מאותה נקודה, ההפרש ביניהם הוא הווקטור שמחבר את הראשים, והוא מצביע **אל** הראש של הווקטור שממנו מחסרים. אותו כלל בכתיב אחר, שנשתמש בו הרבה: לכל נקודה $O$,

$$\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}.$$

"סוף פחות התחלה".

### 6. כפל וקטור בסקלר

**הגדרה.** יהי $t$ מספר ממשי ו-$\underline{u}$ וקטור. המכפלה $t\cdot\underline{u}$ (כותבים גם $t\underline{u}$) היא וקטור:

- **גודלו** הוא $|t|\cdot|\underline{u}|$.
- **כיוונו** ככיוון $\underline{u}$ אם $t>0$, והפוך לכיוון $\underline{u}$ אם $t<0$.
- אם $t=0$ או $\underline{u}=\underline{0}$, המכפלה היא $\underline{0}$.

למשל: $2\underline{u}$ הוא וקטור באותו כיוון וארוך פי $2$. הווקטור $-\frac{1}{2}\underline{u}$ הוא בכיוון ההפוך ואורכו חצי. ובפרט $(-1)\cdot\underline{u}=-\underline{u}$, הווקטור הנגדי.

דוגמה גאומטרית: אם $M$ היא אמצע הקטע $AB$, אז $\overrightarrow{AM}=\frac{1}{2}\overrightarrow{AB}$ וגם $\overrightarrow{AM}=\overrightarrow{MB}$.

שימו לב: כפל בסקלר אינו משנה את הישר שעליו הווקטור מונח, אלא רק את אורכו ואת הצד שאליו הוא מצביע. על הרעיון הזה בנוי שיעור 02.

### 7. חוקי הפעולות

אלה החוקים שהתוכנית מונה. לכל הווקטורים $\underline{u}$, $\underline{v}$, $\underline{w}$ ולכל הסקלרים $s$, $t$:

**חוקי החיבור**

| שם | החוק |
|---|---|
| סגירות | $\underline{u}+\underline{v}$ הוא וקטור |
| חילוף | $\underline{u}+\underline{v}=\underline{v}+\underline{u}$ |
| קיבוץ | $(\underline{u}+\underline{v})+\underline{w}=\underline{u}+(\underline{v}+\underline{w})$ |
| וקטור האפס | $\underline{u}+\underline{0}=\underline{0}+\underline{u}=\underline{u}$ |
| וקטור נגדי | $\underline{u}+(-\underline{u})=\underline{0}$ |

**חוקי הכפל בסקלר**

| שם | החוק |
|---|---|
| סגירות | $t\cdot\underline{u}$ הוא וקטור |
| כפל ב-$1$ | $1\cdot\underline{u}=\underline{u}$ |
| קיבוץ | $s(t\underline{u})=(st)\underline{u}$ |
| פילוג מעל חיבור סקלרים | $(s+t)\underline{u}=s\underline{u}+t\underline{u}$ |
| פילוג מעל חיבור וקטורים | $t(\underline{u}+\underline{v})=t\underline{u}+t\underline{v}$ |

**למה החוקים נכונים?** כמה הסברים קצרים:

- **חילוף.** מציירים את $\underline{u}$ ואת $\underline{v}$ מאותה נקודה ומשלימים למקבילית. אם הולכים קודם לאורך $\underline{u}$ ואחר כך לאורך $\underline{v}$, או קודם לאורך $\underline{v}$ ואחר כך לאורך $\underline{u}$, מגיעים לאותו קודקוד: הקודקוד שמול נקודת המוצא. שני הסכומים הם אותו אלכסון.
- **קיבוץ.** נסמן $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{BC}$, $\underline{w}=\overrightarrow{CD}$. אז $(\underline{u}+\underline{v})+\underline{w}=\overrightarrow{AC}+\overrightarrow{CD}=\overrightarrow{AD}$, וגם $\underline{u}+(\underline{v}+\underline{w})=\overrightarrow{AB}+\overrightarrow{BD}=\overrightarrow{AD}$.
- **וקטור האפס.** $\overrightarrow{AB}+\overrightarrow{BB}=\overrightarrow{AB}$ לפי כלל המשולש.
- **פילוג מעל חיבור וקטורים** (עבור $t>0$). מציירים משולש $ABC$ עם $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{BC}=\underline{v}$, ולכן $\overrightarrow{AC}=\underline{u}+\underline{v}$. מגדילים את המשולש פי $t$ מהקודקוד $A$. מתקבל משולש דומה שצלעותיו מקבילות לצלעות המקוריות וארוכות פי $t$. הצלעות שלו הן $t\underline{u}$, $t\underline{v}$ ו-$t(\underline{u}+\underline{v})$, ולפי כלל המשולש $t\underline{u}+t\underline{v}=t(\underline{u}+\underline{v})$.
- **קיבוץ ופילוג מעל חיבור סקלרים.** כל הווקטורים $s\underline{u}$, $t\underline{u}$, $(st)\underline{u}$, $(s+t)\underline{u}$ מונחים על אותו ישר, ולכן מספיק לבדוק אורך וצד, כמו בחשבון על ציר המספרים.

**מה מרוויחים מהחוקים?** אפשר לחשב בווקטורים כמעט כמו באלגברה רגילה: לפתוח סוגריים, לכנס איברים דומים, להעביר אגפים במשוואה, ולכפול את שני האגפים במספר. למשל:

$$2(\underline{u}+\underline{v})-\underline{u}=2\underline{u}+2\underline{v}-\underline{u}=\underline{u}+2\underline{v}.$$

**מה אסור?** אין חילוק בווקטור. אין משמעות ל"וקטור גדול מווקטור" (אפשר להשוות רק גדלים). ואי אפשר לחבר וקטור למספר.

### 8. "ללכת במסלול": להביע וקטור בעזרת וקטורים אחרים

זו המיומנות החשובה ביותר בשיעור, והיא תחזור בכל שאלת וקטורים.

כדי להביע את $\overrightarrow{PQ}$ בעזרת וקטורים נתונים:

1. בוחרים **מסלול** מ-$P$ ל-$Q$ שעובר לאורך קטעים שהווקטורים שלהם ידועים. לפי כלל המצולע, $\overrightarrow{PQ}$ שווה לסכום הווקטורים שלאורך המסלול.
2. קטע שהולכים בו **בכיוון החץ** הנתון נכנס עם סימן פלוס. קטע שהולכים בו **נגד כיוון החץ** נכנס עם סימן מינוס.
3. מחליפים כל קטע בווקטור השווה לו (צלעות נגדיות במקבילית, מקצועות מקבילים בתיבה).
4. מפשטים בעזרת החוקים.

כל מסלול מ-$P$ ל-$Q$ נותן אותה תשובה. אם קיבלתם שתי תשובות שונות בשני מסלולים, יש טעות באחד מהם. זו דרך טובה לבדוק את עצמכם.

### 9. חיבור וקטורים בהקשר: העתק, מהירות וכוח

- **העתקים** מתחברים ראש לזנב: ההעתק הכולל הוא הסכום.
- **מהירויות:** מהירות של סירה ביחס לקרקע היא הסכום של מהירותה ביחס למים ושל מהירות הזרם.
- **כוחות:** כמה כוחות שפועלים יחד על גוף שקולים לכוח אחד, סכום הכוחות, שנקרא **הכוח השקול**.
- **שיווי משקל:** הכוחות בשיווי משקל כשהשקול הוא $\underline{0}$. אם שלושה כוחות בשיווי משקל, $\underline{F_1}+\underline{F_2}+\underline{F_3}=\underline{0}$, ולכן $\underline{F_3}=-(\underline{F_1}+\underline{F_2})$: הכוח השלישי נגדי לשקול של שני האחרים.

כששני הווקטורים **מאונכים**, מחשבים את גודל הסכום במשפט פיתגורס. כשהם אינם מאונכים, אפשר לפרק כל וקטור לסכום של וקטור "מזרחה" ווקטור "צפונה", לחבר בנפרד את כל החלקים שמזרחה ואת כל החלקים שצפונה (מותר, בזכות חוקי החילוף והקיבוץ), ואז להשתמש בפיתגורס. כך נפתור את דוגמה 5. את הרעיון הזה נפתח בצורה מסודרת בשיעור 07 (`07-vectors-coordinates.md`).

---

## דוגמאות פתורות

### דוגמה 1 [מקורית]: מסלולים בתיבה

נתונה תיבה $ABCDA'B'C'D'$. הבסיס התחתון הוא המלבן $ABCD$, והבסיס העליון הוא $A'B'C'D'$, כך ש-$A'$ מעל $A$, $B'$ מעל $B$, $C'$ מעל $C$ ו-$D'$ מעל $D$. מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$.

א. מצאו בתיבה שלושה וקטורים נוספים השווים ל-$\underline{u}$.
ב. הביעו בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ את הווקטורים $\overrightarrow{AC}$, $\overrightarrow{BD}$, $\overrightarrow{AC'}$, $\overrightarrow{D'B}$, $\overrightarrow{C'B}$.

**פתרון.**

א. כל פאה של תיבה היא מלבן, ובפרט מקבילית. מהמלבן $ABCD$: $\overrightarrow{DC}=\overrightarrow{AB}=\underline{u}$. מהמלבן $ABB'A'$: $\overrightarrow{A'B'}=\underline{u}$. מהמלבן $A'B'C'D'$: $\overrightarrow{D'C'}=\overrightarrow{A'B'}=\underline{u}$.

באותו אופן $\overrightarrow{BC}=\overrightarrow{A'D'}=\overrightarrow{B'C'}=\underline{v}$ ו-$\overrightarrow{BB'}=\overrightarrow{CC'}=\overrightarrow{DD'}=\underline{w}$.

ב. הולכים במסלולים:

- $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=\underline{u}+\underline{v}$.
- $\overrightarrow{BD}=\overrightarrow{BA}+\overrightarrow{AD}=-\underline{u}+\underline{v}=\underline{v}-\underline{u}$. הלכנו מ-$B$ ל-$A$ נגד כיוון $\underline{u}$, ולכן מינוס.
- $\overrightarrow{AC'}=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CC'}=\underline{u}+\underline{v}+\underline{w}$.
- $\overrightarrow{D'B}=\overrightarrow{D'D}+\overrightarrow{DA}+\overrightarrow{AB}=-\underline{w}-\underline{v}+\underline{u}=\underline{u}-\underline{v}-\underline{w}$.
- $\overrightarrow{C'B}=\overrightarrow{C'C}+\overrightarrow{CB}=-\underline{w}-\underline{v}$.

בדיקה במסלול אחר: $\overrightarrow{D'B}=\overrightarrow{D'C'}+\overrightarrow{C'B}=\underline{u}+(-\underline{v}-\underline{w})$. אותה תשובה.

### דוגמה 2 [מקורית]: פישוט ביטוי

פשטו: $3(\underline{u}-2\underline{v})-2(\underline{u}+\underline{v})+\frac{1}{2}(4\underline{v}-2\underline{u})$.

**פתרון.** פותחים סוגריים לפי חוק הפילוג ולפי חוק הקיבוץ של הכפל בסקלר:

$$3\underline{u}-6\underline{v}-2\underline{u}-2\underline{v}+2\underline{v}-\underline{u}.$$

מכנסים איברים דומים (חילוף, קיבוץ ופילוג מעל חיבור סקלרים):

$$(3-2-1)\underline{u}+(-6-2+2)\underline{v}=0\cdot\underline{u}-6\underline{v}=-6\underline{v}.$$

### דוגמה 3 [מקורית]: משושה משוכלל

$ABCDEF$ הוא משושה משוכלל (הקודקודים לפי הסדר) שמרכזו $O$. מסמנים $\overrightarrow{OA}=\underline{a}$, $\overrightarrow{OB}=\underline{b}$.
הביעו בעזרת $\underline{a}$ ו-$\underline{b}$ את $\overrightarrow{AB}$, $\overrightarrow{OC}$, $\overrightarrow{OD}$, $\overrightarrow{OE}$, $\overrightarrow{OF}$, $\overrightarrow{BC}$, $\overrightarrow{CD}$, $\overrightarrow{AD}$.

**פתרון.** העובדה הגאומטרית שנשתמש בה: הקטעים מהמרכז לקודקודים מחלקים משושה משוכלל לשישה משולשים שווי צלעות. לכן כל צלע של המשושה שווה באורכה למרחק מהמרכז לקודקוד, והמרכז $O$ הוא אמצע כל אחד מהאלכסונים הראשיים $AD$, $BE$, $CF$.

- $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}=\underline{b}-\underline{a}$ ("סוף פחות התחלה").
- במרובע $OABC$ כל ארבע הצלעות שוות ($OA=AB=BC=CO$), ולכן הוא מעוין, ובפרט מקבילית. מכאן $\overrightarrow{OC}=\overrightarrow{AB}=\underline{b}-\underline{a}$.
- $O$ אמצע $AD$, ולכן $\overrightarrow{OD}=-\overrightarrow{OA}=-\underline{a}$. באותו אופן $\overrightarrow{OE}=-\underline{b}$ ו-$\overrightarrow{OF}=-\overrightarrow{OC}=\underline{a}-\underline{b}$.
- $\overrightarrow{BC}=\overrightarrow{OC}-\overrightarrow{OB}=(\underline{b}-\underline{a})-\underline{b}=-\underline{a}$. (מתאים למעוין $OABC$: $\overrightarrow{BC}=\overrightarrow{AO}$.)
- $\overrightarrow{CD}=\overrightarrow{OD}-\overrightarrow{OC}=-\underline{a}-(\underline{b}-\underline{a})=-\underline{b}$.
- $\overrightarrow{AD}=\overrightarrow{OD}-\overrightarrow{OA}=-\underline{a}-\underline{a}=-2\underline{a}$.

### דוגמה 4 [מקורית]: העתק וכוח

א. מטייל הולך $3$ ק"מ מזרחה ואחר כך $4$ ק"מ צפונה. מהו ההעתק הכולל שלו?
ב. שני כוחות פועלים על גוף. גודל כל אחד מהם $10$ ניוטון, והזווית ביניהם $60^\circ$. מהו גודל הכוח השקול ומה כיוונו?

**פתרון.**

א. שני ההעתקים מאונכים, והם מונחים ראש לזנב. ההעתק הכולל הוא היתר במשולש ישר זווית שניצביו $3$ ו-$4$:

$$\sqrt{3^2+4^2}=\sqrt{25}=5 \text{ ק"מ}.$$

הכיוון: הזווית $\alpha$ בין ההעתק הכולל לכיוון מזרח מקיימת $\tan\alpha=\frac{4}{3}$, ולכן $\alpha\approx 53.13^\circ$ צפונה מהמזרח.

שימו לב: המטייל הלך $7$ ק"מ, אבל גודל ההעתק הוא $5$ ק"מ. אורכים אינם מתחברים כמו וקטורים.

ב. מציירים את שני הכוחות מאותה נקודה ומשלימים למקבילית. הצלעות שוות, ולכן זהו מעוין, והשקול הוא האלכסון שלו. אלכסון במעוין חוצה את הזווית, ולכן השקול יוצר זווית של $30^\circ$ עם כל אחד מהכוחות.

האלכסון השני מאונך לראשון וחוצה אותו. במשולש ישר הזווית שנוצר, היתר הוא $10$ והזווית $30^\circ$, ולכן חצי האלכסון הוא $10\cos 30^\circ=5\sqrt{3}$. גודל השקול:

$$2\cdot 5\sqrt{3}=10\sqrt{3}\approx 17.32 \text{ ניוטון}.$$

שוב: $17.32$ ולא $20$.

### דוגמה 5 [מהתוכנית]: המטיילת בג'ונגל

מקור: תוכנית הלימודים, נספח 2, דוגמה 2, חלק 1 (עמ' 17–18). הניסוח כאן מקוצר.

מטיילת יוצאת מהמחנה. ביום הראשון היא הולכת $7$ ק"מ בכיוון $45^\circ$ ($45^\circ$ צפונה מהמזרח). ביום השני היא הולכת $6$ ק"מ בכיוון $300^\circ$ ($60^\circ$ דרומה מהמזרח). ביום השלישי היא הולכת $8$ ק"מ בכיוון $150^\circ$ ($30^\circ$ צפונה מהמערב). חבר יוצא מהמחנה ורוצה להגיע אליה. באיזה כיוון ולאיזה מרחק עליו ללכת?

**פתרון.** החבר צריך ללכת לאורך סכום שלושת ההעתקים. מפרקים כל העתק לחלק "מזרחה" ולחלק "צפונה" בעזרת משולש ישר זווית. חלק שמכוון מערבה או דרומה נרשם בסימן מינוס.

| יום | מזרחה (ק"מ) | צפונה (ק"מ) |
|---|---|---|
| 1 | $7\cos 45^\circ\approx 4.950$ | $7\sin 45^\circ\approx 4.950$ |
| 2 | $6\cos 60^\circ=3$ | $-6\sin 60^\circ\approx -5.196$ |
| 3 | $-8\cos 30^\circ\approx -6.928$ | $8\sin 30^\circ=4$ |
| סכום | $\approx 1.021$ | $\approx 3.754$ |

ההעתק הכולל הוא $1.021$ ק"מ מזרחה ועוד $3.754$ ק"מ צפונה. שני החלקים מאונכים, ולכן:

$$\text{מרחק}=\sqrt{1.021^2+3.754^2}\approx 3.89 \text{ ק"מ},\qquad \tan\alpha=\frac{3.754}{1.021}\ \Rightarrow\ \alpha\approx 74.78^\circ.$$

**תשובה:** כ-$3.89$ ק"מ בכיוון $74.78^\circ$ צפונה מהמזרח. זו גם התשובה שמודפסת בתוכנית.

---

## תרגול מדורג

בשיעור הזה אין תרגילים מבחינות בגרות. הסבר ב"מקורות".

### רמה א: בסיסי

**א1 [מקורית].** $ABCD$ מקבילית, ו-$M$ נקודת המפגש של אלכסוניה. קבעו לגבי כל טענה אם היא נכונה תמיד, ונמקו.

1. $\overrightarrow{AB}=\overrightarrow{DC}$
2. $\overrightarrow{AD}=\overrightarrow{CB}$
3. $\overrightarrow{AM}=\overrightarrow{MC}$
4. $\overrightarrow{MB}=\overrightarrow{MD}$
5. $|\overrightarrow{AC}|=|\overrightarrow{BD}|$

**א2 [מקורית].** כתבו כווקטור אחד:

1. $\overrightarrow{AB}+\overrightarrow{BC}$
2. $\overrightarrow{PQ}-\overrightarrow{PR}$
3. $\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA}$
4. $\overrightarrow{MN}+\overrightarrow{KM}$
5. $\overrightarrow{AB}-\overrightarrow{CB}$

**א3 [מקורית].** פשטו:

1. $2(\underline{u}+3\underline{v})-3(2\underline{u}-\underline{v})$
2. $\frac{1}{2}(4\underline{u}-6\underline{v})+3\underline{v}$
3. $-(\underline{u}-\underline{v})+2(\underline{u}-\underline{v})-(\underline{v}-\underline{u})$

**א4 [מקורית].** נתון $|\underline{u}|=6$.

1. חשבו את $|2\underline{u}|$, את $\left|-\frac{1}{2}\underline{u}\right|$ ואת $|0\cdot\underline{u}|$.
2. מצאו את כל ערכי $t$ שעבורם $|t\underline{u}|=15$.

**א5 [מקורית].** מצאו את הווקטור $\underline{x}$ אם $3\underline{x}-2\underline{u}=\underline{x}+4\underline{v}$.

### רמה ב: בינוני

**ב1 [מקורית].** במשולש $ABC$ הנקודה $M$ היא אמצע הצלע $BC$. מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הביעו בעזרת $\underline{u}$ ו-$\underline{v}$ את $\overrightarrow{BC}$, $\overrightarrow{BM}$, $\overrightarrow{AM}$.

**ב2 [מקורית].** בתיבה $ABCDA'B'C'D'$ (הסימון כמו בדוגמה 1) מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. הנקודה $M$ היא אמצע המקצוע $CC'$. הביעו בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$ את $\overrightarrow{BD'}$, $\overrightarrow{A'C}$, $\overrightarrow{AM}$, $\overrightarrow{MA'}$.

**ב3 [מקורית].** $ABCD$ טרפז שבו $AB\parallel DC$, והבסיס $DC$ ארוך פי $2$ מהבסיס $AB$. מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$.

1. הביעו בעזרת $\underline{u}$ ו-$\underline{v}$ את $\overrightarrow{DC}$, $\overrightarrow{AC}$, $\overrightarrow{BC}$, $\overrightarrow{BD}$.
2. פשטו את $\overrightarrow{CA}+\overrightarrow{AB}+\overrightarrow{BD}$ והביעו את התוצאה בעזרת $\underline{u}$.

**ב4 [מקורית].** סירה חוצה נהר שרוחבו $100$ מטר. מהירות הסירה ביחס למים היא $4$ מטר לשנייה, בכיוון מאונך לגדה. מהירות הזרם היא $3$ מטר לשנייה, בכיוון מקביל לגדה.

1. מהו גודל מהירות הסירה ביחס לקרקע?
2. כמה זמן נמשכת החצייה?
3. כמה מטרים נסחפת הסירה לאורך הגדה עד שהיא מגיעה לצד השני?
4. מהו אורך הדרך שהסירה עוברת ביחס לקרקע?

**ב5 [מקורית].** שלושה כוחות פועלים על טבעת והיא נשארת במנוחה. הכוח הראשון הוא $6$ ניוטון מזרחה, והשני $8$ ניוטון צפונה. מצאו את גודלו ואת כיוונו של הכוח השלישי.

**ב6 [מקורית].** $A$, $B$, $C$, $D$ הן ארבע נקודות במרחב, ונתון $\overrightarrow{AB}=\overrightarrow{DC}$. הוכיחו בעזרת חוקי החיבור בלבד כי $\overrightarrow{AD}=\overrightarrow{BC}$.

### רמה ג: ברמת בגרות

**ג1 [מהתוכנית].** מקור: תוכנית הלימודים, נספח 2, דוגמה 14 (עמ' 21). התוכנית מציינת שהתרגיל לקוח מהספר "וקטורים" מאת אורי רימון ושמשון עמיצור, עמ' 11.

בטטראדר $ABCD$ כלשהו מסמנים $\underline{a}=\overrightarrow{AB}$, $\underline{b}=\overrightarrow{BC}$, $\underline{c}=\overrightarrow{AD}$.

1. הביעו את שאר מקצועות הטטראדר בעזרת $\underline{a}$, $\underline{b}$ ו-$\underline{c}$.
2. הוכיחו כי $\overrightarrow{AC}+\overrightarrow{BD}=\overrightarrow{AD}+\overrightarrow{BC}$, והציגו את הווקטור הזה בעזרת $\underline{a}$, $\underline{b}$ ו-$\underline{c}$.
3. האם המסקנה נכונה גם כאשר הנקודות $A$, $B$, $C$, $D$ נמצאות באותו מישור?

**ג2 [מקורית].** $ABCDEF$ משושה משוכלל (הקודקודים לפי הסדר). מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{BC}=\underline{v}$.

1. הביעו בעזרת $\underline{u}$ ו-$\underline{v}$ את $\overrightarrow{AD}$, $\overrightarrow{CD}$, $\overrightarrow{DE}$, $\overrightarrow{EF}$, $\overrightarrow{FA}$.
2. הביעו בעזרת $\underline{u}$ ו-$\underline{v}$ את $\overrightarrow{AC}$, $\overrightarrow{AE}$, $\overrightarrow{CE}$.
3. הוכיחו כי $\overrightarrow{AC}+\overrightarrow{AE}=\frac{3}{2}\overrightarrow{AD}$.

**ג3 [מהתוכנית].** מקור: תוכנית הלימודים, נספח 2, דוגמה 8 (עמ' 19–20). הניסוח כאן מקוצר, והחלוקה לסעיפים היא שלנו.

לפי התוכנית, הקוטביות של מולקולה היא הסכום הווקטורי של הקוטביות של הקשרים הכימיים שבה, והכיוון של וקטור הקוטביות של קשר הוא כיוון הישר שמחבר את גרעיני שני האטומים הקשורים. הניחו שבכל מולקולה שלושת וקטורי הקשר שווים בגודלם, שגודלם אינו אפס, ושכולם יוצאים מהגרעין המרכזי.

1. במולקולה $\mathrm{BH_3}$ ארבעת הגרעינים במישור אחד: גרעיני המימן בקירוב בקודקודי משולש שווה צלעות, וגרעין הבור בקירוב במרכז המעגל החוסם את המשולש. הוכיחו שהקוטביות של המולקולה היא אפס.
2. המולקולה $\mathrm{NH_3}$ היא פירמידה משולשת: גרעיני המימן בקודקודי משולש שווה צלעות, וגרעין החנקן $N$ בקודקוד הרביעי, מחוץ למישור המשולש ובמרחק שווה משלושת גרעיני המימן. הוכיחו שהקוטביות של המולקולה אינה אפס.

---

## פתרונות מפורטים

### פתרון א1

1. **נכון.** במקבילית $ABCD$ הצלעות $AB$ ו-$DC$ מקבילות, שוות ומכוונות לאותו צד (מבחן המקבילית).
2. **לא נכון.** $\overrightarrow{AD}=\overrightarrow{BC}$, והווקטור $\overrightarrow{CB}$ נגדי לו: $\overrightarrow{AD}=-\overrightarrow{CB}$. אותו אורך, כיוון הפוך.
3. **נכון.** האלכסונים במקבילית חוצים זה את זה, ולכן $M$ אמצע $AC$. הווקטורים $\overrightarrow{AM}$ ו-$\overrightarrow{MC}$ על אותו ישר, באותו אורך ובאותו כיוון.
4. **לא נכון.** $M$ אמצע $BD$, ולכן $\overrightarrow{MB}$ ו-$\overrightarrow{MD}$ שווים באורכם אך הפוכים בכיוונם: $\overrightarrow{MB}=-\overrightarrow{MD}$.
5. **לא נכון תמיד.** אלכסוני מקבילית שווים באורכם רק כשהיא מלבן.

### פתרון א2

1. $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$ (כלל המשולש).
2. $\overrightarrow{PQ}-\overrightarrow{PR}=\overrightarrow{RQ}$ (שני וקטורים מאותה נקודה: ההפרש מחבר את הראשים, אל הראש של הראשון). בפירוט: $\overrightarrow{PQ}+\overrightarrow{RP}=\overrightarrow{RP}+\overrightarrow{PQ}=\overrightarrow{RQ}$.
3. $\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA}=\overrightarrow{AC}+\overrightarrow{CA}=\overrightarrow{AA}=\underline{0}$. מסלול סגור נותן תמיד את וקטור האפס.
4. $\overrightarrow{MN}+\overrightarrow{KM}=\overrightarrow{KM}+\overrightarrow{MN}=\overrightarrow{KN}$ (חילוף, ואז כלל המשולש).
5. $\overrightarrow{AB}-\overrightarrow{CB}=\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$.

### פתרון א3

1. $2\underline{u}+6\underline{v}-6\underline{u}+3\underline{v}=-4\underline{u}+9\underline{v}$.
2. $2\underline{u}-3\underline{v}+3\underline{v}=2\underline{u}$.
3. $-\underline{u}+\underline{v}+2\underline{u}-2\underline{v}-\underline{v}+\underline{u}=(-1+2+1)\underline{u}+(1-2-1)\underline{v}=2\underline{u}-2\underline{v}$.

### פתרון א4

1. לפי ההגדרה $|t\underline{u}|=|t|\cdot|\underline{u}|$:
   $|2\underline{u}|=2\cdot 6=12$; $\left|-\frac{1}{2}\underline{u}\right|=\frac{1}{2}\cdot 6=3$; $|0\cdot\underline{u}|=0$.
2. $|t|\cdot 6=15$, ולכן $|t|=\frac{15}{6}=\frac{5}{2}$. שני פתרונות: $t=\frac{5}{2}$ או $t=-\frac{5}{2}$. הראשון נותן וקטור בכיוון $\underline{u}$, והשני וקטור בכיוון ההפוך.

### פתרון א5

מעבירים אגפים כמו במשוואה רגילה:

$$3\underline{x}-\underline{x}=2\underline{u}+4\underline{v}\ \Rightarrow\ 2\underline{x}=2\underline{u}+4\underline{v}.$$

כופלים את שני האגפים ב-$\frac{1}{2}$:

$$\underline{x}=\underline{u}+2\underline{v}.$$

בדיקה: אגף שמאל $3(\underline{u}+2\underline{v})-2\underline{u}=\underline{u}+6\underline{v}$. אגף ימין $\underline{u}+2\underline{v}+4\underline{v}=\underline{u}+6\underline{v}$. שווים.

### פתרון ב1

- $\overrightarrow{BC}=\overrightarrow{AC}-\overrightarrow{AB}=\underline{v}-\underline{u}$.
- $M$ אמצע $BC$, ולכן $\overrightarrow{BM}=\frac{1}{2}\overrightarrow{BC}=\frac{1}{2}(\underline{v}-\underline{u})$.
- $\overrightarrow{AM}=\overrightarrow{AB}+\overrightarrow{BM}=\underline{u}+\frac{1}{2}\underline{v}-\frac{1}{2}\underline{u}=\frac{1}{2}\underline{u}+\frac{1}{2}\underline{v}=\frac{1}{2}(\underline{u}+\underline{v})$.

התוצאה האחרונה שווה לזכור: הווקטור מקודקוד אל אמצע הצלע שמולו הוא חצי מסכום שני וקטורי הצלעות שיוצאים מאותו קודקוד.

### פתרון ב2

מקצועות מקבילים בתיבה נותנים וקטורים שווים (ראו דוגמה 1).

- $\overrightarrow{BD'}=\overrightarrow{BA}+\overrightarrow{AD}+\overrightarrow{DD'}=-\underline{u}+\underline{v}+\underline{w}$.
- $\overrightarrow{A'C}=\overrightarrow{A'A}+\overrightarrow{AB}+\overrightarrow{BC}=-\underline{w}+\underline{u}+\underline{v}=\underline{u}+\underline{v}-\underline{w}$.
- $\overrightarrow{CM}=\frac{1}{2}\overrightarrow{CC'}=\frac{1}{2}\underline{w}$, ולכן $\overrightarrow{AM}=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CM}=\underline{u}+\underline{v}+\frac{1}{2}\underline{w}$.
- $\overrightarrow{MA'}=\overrightarrow{MA}+\overrightarrow{AA'}=-\left(\underline{u}+\underline{v}+\frac{1}{2}\underline{w}\right)+\underline{w}=-\underline{u}-\underline{v}+\frac{1}{2}\underline{w}$.

### פתרון ב3

1. $DC$ מקביל ל-$AB$ וארוך ממנו פי $2$, ובטרפז $ABCD$ הבסיסים $\overrightarrow{AB}$ ו-$\overrightarrow{DC}$ מכוונים לאותו צד. לכן $\overrightarrow{DC}=2\underline{u}$.
   - $\overrightarrow{AC}=\overrightarrow{AD}+\overrightarrow{DC}=\underline{v}+2\underline{u}=2\underline{u}+\underline{v}$.
   - $\overrightarrow{BC}=\overrightarrow{BA}+\overrightarrow{AC}=-\underline{u}+2\underline{u}+\underline{v}=\underline{u}+\underline{v}$.
   - $\overrightarrow{BD}=\overrightarrow{BA}+\overrightarrow{AD}=\underline{v}-\underline{u}$.
2. לפי כלל המצולע, $\overrightarrow{CA}+\overrightarrow{AB}+\overrightarrow{BD}=\overrightarrow{CD}$. ו-$\overrightarrow{CD}=-\overrightarrow{DC}=-2\underline{u}$.
   בדיקה בחישוב ישיר: $-(2\underline{u}+\underline{v})+\underline{u}+(\underline{v}-\underline{u})=-2\underline{u}$.

### פתרון ב4

מהירות הסירה ביחס לקרקע היא סכום שני וקטורים מאונכים: $4$ מטר לשנייה בניצב לגדה ו-$3$ מטר לשנייה לאורך הגדה.

1. $\sqrt{4^2+3^2}=5$ מטר לשנייה.
2. את רוחב הנהר "אוכל" רק החלק של המהירות שמאונך לגדה: $\frac{100}{4}=25$ שניות.
3. במשך $25$ שניות הזרם מסיע את הסירה $3\cdot 25=75$ מטר לאורך הגדה.
4. $5\cdot 25=125$ מטר. בדיקה בפיתגורס: $\sqrt{100^2+75^2}=\sqrt{15625}=125$.

### פתרון ב5

הטבעת במנוחה, ולכן הכוחות בשיווי משקל: $\underline{F_1}+\underline{F_2}+\underline{F_3}=\underline{0}$, כלומר $\underline{F_3}=-(\underline{F_1}+\underline{F_2})$.

השקול של שני הכוחות הראשונים: הם מאונכים, ולכן גודלו $\sqrt{6^2+8^2}=10$ ניוטון. כיוונו: זווית $\alpha$ צפונה מהמזרח, עם $\tan\alpha=\frac{8}{6}$, כלומר $\alpha\approx 53.13^\circ$.

הכוח השלישי נגדי לשקול: גודלו $10$ ניוטון, וכיוונו $53.13^\circ$ דרומה מהמערב.

### פתרון ב6

הולכים מ-$A$ ל-$D$ דרך $B$ ו-$C$:

$$\overrightarrow{AD}=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}.$$

נתון $\overrightarrow{AB}=\overrightarrow{DC}$, ו-$\overrightarrow{CD}=-\overrightarrow{DC}$. מציבים:

$$\overrightarrow{AD}=\overrightarrow{DC}+\overrightarrow{BC}-\overrightarrow{DC}=\overrightarrow{BC}.$$

השתמשנו בחוק החילוף, בחוק הקיבוץ, בווקטור הנגדי ובווקטור האפס. ההוכחה אינה מניחה שהנקודות במישור אחד, וגם לא שהן אינן על ישר אחד.

### פתרון ג1

1. לטטראדר שישה מקצועות. שלושה נתונים: $\overrightarrow{AB}=\underline{a}$, $\overrightarrow{BC}=\underline{b}$, $\overrightarrow{AD}=\underline{c}$. השלושה האחרים:
   - $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=\underline{a}+\underline{b}$.
   - $\overrightarrow{BD}=\overrightarrow{BA}+\overrightarrow{AD}=\underline{c}-\underline{a}$.
   - $\overrightarrow{CD}=\overrightarrow{CA}+\overrightarrow{AD}=-(\underline{a}+\underline{b})+\underline{c}=\underline{c}-\underline{a}-\underline{b}$.
2. אגף שמאל: $\overrightarrow{AC}+\overrightarrow{BD}=(\underline{a}+\underline{b})+(\underline{c}-\underline{a})=\underline{b}+\underline{c}$.
   אגף ימין: $\overrightarrow{AD}+\overrightarrow{BC}=\underline{c}+\underline{b}=\underline{b}+\underline{c}$.
   שני האגפים שווים ל-$\underline{b}+\underline{c}$.
3. **כן.** בהוכחה השתמשנו רק בכלל המשולש ובחוקי החיבור, והם נכונים לכל ארבע נקודות, בין שהן במישור אחד ובין שלא. בשום שלב לא נעזרנו בכך ש-$ABCD$ הוא טטראדר.

### פתרון ג2

נסמן ב-$O$ את מרכז המשושה. כמו בדוגמה 3, המשולשים שקודקודם ב-$O$ שווי צלעות. לכן המרובע $ABCO$ הוא מעוין ($AB=BC=CO=OA$), ומכאן $\overrightarrow{AO}=\overrightarrow{BC}=\underline{v}$ ו-$\overrightarrow{OC}=\overrightarrow{AB}=\underline{u}$.

1. - $O$ אמצע $AD$, ולכן $\overrightarrow{AD}=2\overrightarrow{AO}=2\underline{v}$.
   - $\overrightarrow{OD}=\overrightarrow{AO}=\underline{v}$, ולכן $\overrightarrow{CD}=\overrightarrow{CO}+\overrightarrow{OD}=-\underline{u}+\underline{v}=\underline{v}-\underline{u}$.
   - $\overrightarrow{DE}=\overrightarrow{DO}+\overrightarrow{OE}$. כאן $\overrightarrow{DO}=-\underline{v}$. הנקודה $O$ היא אמצע $BE$, ולכן $\overrightarrow{OE}=\overrightarrow{BO}=\overrightarrow{BA}+\overrightarrow{AO}=-\underline{u}+\underline{v}$. מכאן $\overrightarrow{DE}=-\underline{v}-\underline{u}+\underline{v}=-\underline{u}$.
   - $\overrightarrow{EF}=\overrightarrow{EO}+\overrightarrow{OF}$. כאן $\overrightarrow{EO}=-\overrightarrow{OE}=\underline{u}-\underline{v}$. הנקודה $O$ היא אמצע $CF$, ולכן $\overrightarrow{OF}=\overrightarrow{CO}=-\underline{u}$. מכאן $\overrightarrow{EF}=\underline{u}-\underline{v}-\underline{u}=-\underline{v}$.
   - $\overrightarrow{FA}=\overrightarrow{FO}+\overrightarrow{OA}=\underline{u}-\underline{v}$.

   בדיקה: סכום שש הצלעות לפי הסדר צריך להיות $\underline{0}$ (מסלול סגור): $\underline{u}+\underline{v}+(\underline{v}-\underline{u})-\underline{u}-\underline{v}+(\underline{u}-\underline{v})=\underline{0}$.
2. - $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=\underline{u}+\underline{v}$.
   - $\overrightarrow{AE}=\overrightarrow{AD}+\overrightarrow{DE}=2\underline{v}-\underline{u}$.
   - $\overrightarrow{CE}=\overrightarrow{CD}+\overrightarrow{DE}=(\underline{v}-\underline{u})-\underline{u}=\underline{v}-2\underline{u}$.
3. $\overrightarrow{AC}+\overrightarrow{AE}=(\underline{u}+\underline{v})+(2\underline{v}-\underline{u})=3\underline{v}$. מצד שני $\frac{3}{2}\overrightarrow{AD}=\frac{3}{2}\cdot 2\underline{v}=3\underline{v}$. שני הביטויים שווים.

### פתרון ג3

1. נסמן את שלושת וקטורי הקשר ב-$\underline{a}$, $\underline{b}$, $\underline{c}$. הם יוצאים ממרכז המעגל החוסם של משולש שווה צלעות אל קודקודיו. לכן הם שווים בגודלם, נמצאים במישור אחד, והזווית בין כל שניים מהם היא $120^\circ$.

   מחברים את $\underline{a}$ ואת $\underline{b}$ בכלל המקבילית. המקבילית היא מעוין (צלעות שוות) שזוויתו $120^\circ$. האלכסון $\underline{a}+\underline{b}$ חוצה את הזווית, ולכן הוא יוצר $60^\circ$ עם $\underline{a}$. המשולש שצלעותיו $\underline{a}$, $\underline{b}$ (מועתק) ו-$\underline{a}+\underline{b}$ הוא שווה שוקיים עם זווית של $60^\circ$ בין שוק לבסיס, ולכן הוא שווה צלעות. מכאן $|\underline{a}+\underline{b}|=|\underline{a}|=|\underline{c}|$.

   הכיוון: $\underline{a}+\underline{b}$ יוצר $60^\circ$ עם $\underline{a}$ ו-$60^\circ$ עם $\underline{b}$. הווקטור $\underline{c}$ יוצר $120^\circ$ עם כל אחד מהם, ולכן הנגדי לו, $-\underline{c}$, יוצר $60^\circ$ עם כל אחד מהם ונמצא באותו מישור, בין $\underline{a}$ ל-$\underline{b}$. כלומר $\underline{a}+\underline{b}$ ו-$-\underline{c}$ שווים בגודלם ובכיוונם:

   $$\underline{a}+\underline{b}=-\underline{c}\quad\Rightarrow\quad\underline{a}+\underline{b}+\underline{c}=\underline{0}.$$

   הקוטביות של $\mathrm{BH_3}$ היא אפס.

2. נסמן את גרעיני המימן ב-$A$, $B$, $C$, ואת מרכז המעגל החוסם של המשולש $ABC$ ב-$G$. הווקטורים $\overrightarrow{NA}$, $\overrightarrow{NB}$, $\overrightarrow{NC}$ שווים באורכם (נתון), וכל וקטור קשר מונח על אחד מהם. שלושת וקטורי הקשר שווים בגודלם ושלושתם יוצאים מ-$N$, ולכן הם $k\overrightarrow{NA}$, $k\overrightarrow{NB}$, $k\overrightarrow{NC}$ עם אותו סקלר $k>0$. סכומם הוא $k(\overrightarrow{NA}+\overrightarrow{NB}+\overrightarrow{NC})$ (חוק הפילוג), ולכן מספיק לחשב את הסכום שבסוגריים. הולכים לכל קודקוד דרך $G$:

   $$\overrightarrow{NA}+\overrightarrow{NB}+\overrightarrow{NC}=(\overrightarrow{NG}+\overrightarrow{GA})+(\overrightarrow{NG}+\overrightarrow{GB})+(\overrightarrow{NG}+\overrightarrow{GC})=3\overrightarrow{NG}+(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}).$$

   לפי סעיף 1, $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\underline{0}$: אלה שלושה וקטורים ממרכז המעגל החוסם של משולש שווה צלעות אל קודקודיו. לכן

   $$\overrightarrow{NA}+\overrightarrow{NB}+\overrightarrow{NC}=3\overrightarrow{NG}.$$

   הנקודה $N$ אינה במישור $ABC$ והנקודה $G$ במישור הזה, ולכן $N\neq G$ ו-$\overrightarrow{NG}\neq\underline{0}$. מכאן שגם $3k\overrightarrow{NG}\neq\underline{0}$: הקוטביות של $\mathrm{NH_3}$ אינה אפס, והיא מונחת על הישר שמחבר את החנקן עם מרכז משולש המימנים.

---

## טעויות נפוצות

1. **בלבול בין $\overrightarrow{AB}$ ל-$\overrightarrow{BA}$.** אלה וקטורים נגדיים, לא שווים. האות הראשונה היא הזנב.
2. **"אותו אורך, אז שווים".** שוויון וקטורים דורש גם אותו כיוון. במקבילית $ABCD$ מתקיים $|\overrightarrow{AD}|=|\overrightarrow{CB}|$, אבל $\overrightarrow{AD}\neq\overrightarrow{CB}$.
3. **חיבור אורכים במקום חיבור וקטורים.** $|\underline{u}+\underline{v}|$ אינו $|\underline{u}|+|\underline{v}|$ (דוגמה 4: $5$ ולא $7$; $17.32$ ולא $20$).
4. **כיוון ההפרש.** $\overrightarrow{AB}-\overrightarrow{AC}$ הוא $\overrightarrow{CB}$, לא $\overrightarrow{BC}$. אם אינכם בטוחים, כתבו את החיסור כחיבור הנגדי וסדרו ראש לזנב.
5. **שכחת הסימן במסלול.** קטע שהולכים בו נגד כיוון החץ הנתון נכנס במינוס.
6. **ערבוב וקטור ומספר.** אין לכתוב $\underline{u}=5$ או $\underline{u}+\underline{v}=0$. כותבים $|\underline{u}|=5$ ו-$\underline{u}+\underline{v}=\underline{0}$.
7. **סדר האותיות במקבילית.** במקבילית $ABCD$: $\overrightarrow{AB}=\overrightarrow{DC}$ ו-$\overrightarrow{AD}=\overrightarrow{BC}$. הקודקודים רשומים לפי הסדר סביב הצורה.
8. **"הווקטור נמצא במקום אחר, אז הוא וקטור אחר".** מקום הציור אינו חלק מהווקטור. $\overrightarrow{AB}$ ו-$\overrightarrow{D'C'}$ בתיבה הם אותו וקטור.
9. **שכחת הערך המוחלט.** $|t\underline{u}|=|t|\cdot|\underline{u}|$, ולכן $|-3\underline{u}|=3|\underline{u}|$, לא $-3|\underline{u}|$. גודל אינו שלילי.

---

## מבדק הבנה

ענו בלי להציץ, ואז פתחו את התשובה.

**1.** האם $\overrightarrow{AB}=\overrightarrow{BA}$? מתי?

<details>
<summary>תשובה</summary>

רק כאשר $A$ ו-$B$ הן אותה נקודה, ואז שניהם וקטור האפס. בכל מקרה אחר $\overrightarrow{BA}=-\overrightarrow{AB}$: אותו גודל, כיוון הפוך.

</details>

**2.** נכון או לא נכון: "אם $|\underline{u}|=|\underline{v}|$ אז $\underline{u}=\underline{v}$".

<details>
<summary>תשובה</summary>

לא נכון. צריך גם אותו כיוון. למשל $\underline{u}$ ו-$-\underline{u}$ שווים בגודלם ואינם שווים (אם $\underline{u}\neq\underline{0}$).

</details>

**3.** כתבו כווקטור אחד: $\overrightarrow{AB}-\overrightarrow{AC}$.

<details>
<summary>תשובה</summary>

$\overrightarrow{CB}$. בפירוט: $\overrightarrow{AB}+\overrightarrow{CA}=\overrightarrow{CA}+\overrightarrow{AB}=\overrightarrow{CB}$.

</details>

**4.** נתון $|\underline{u}|=4$. מהו $|-3\underline{u}|$, ומה כיוונו של $-3\underline{u}$?

<details>
<summary>תשובה</summary>

$|-3\underline{u}|=|-3|\cdot 4=12$. הכיוון הפוך לכיוון של $\underline{u}$.

</details>

**5.** פשטו: $2(\underline{u}-\underline{v})+3\underline{v}-\underline{u}$.

<details>
<summary>תשובה</summary>

$2\underline{u}-2\underline{v}+3\underline{v}-\underline{u}=\underline{u}+\underline{v}$.

</details>

**6.** שני כוחות מאונכים פועלים על גוף: $5$ ניוטון ו-$12$ ניוטון. מהו גודל הכוח השקול? ומהו הכוח השלישי שיביא לשיווי משקל?

<details>
<summary>תשובה</summary>

גודל השקול: $\sqrt{5^2+12^2}=13$ ניוטון. הכוח השלישי הוא הנגדי לשקול: גודלו $13$ ניוטון וכיוונו הפוך לכיוון השקול.

</details>

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"ב – חמש יח"ל", משרד החינוך. פרק הווקטורים, סעיפים 1–3, עמ' 3–4 (המספר המודפס בתחתית העמוד). חוקי החיבור והכפל בסקלר בסעיף 7 של השיעור הם החוקים שהתוכנית מונה בסעיף 3 שלה.
- **נספח 2 לתוכנית, "דוגמאות לשאלות בנושא וקטורים":** דוגמה 1 (חוק החילוף בעזרת מקבילית, עמ' 17) היא מקור ההסבר לחוק החילוף; דוגמה 2 (עמ' 17–18) היא דוגמה 5 כאן; דוגמה 8 (עמ' 19–20) היא תרגיל ג3; דוגמה 14 (עמ' 21) היא תרגיל ג1.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיפים 1.1.1–1.1.4 ושורת שיעור 01 בסעיף ג'.
- **שאלוני בגרות:** בשיעור הזה אין תרגיל מבחינת בגרות. בשאלוני 035572 שנסקרו במפה (חורף תשפ"ג 2023 עד קיץ תשפ"ו 2026 מועד ב') שאלות הווקטורים נפתחות בסעיף "הביעו באמצעות $\underline{u}$, $\underline{v}$, $\underline{w}$" על נקודות שמוגדרות ביחסים ובפרמטרים. הסעיפים האלה נשענים על המיומנות של השיעור הזה, אבל הם שייכים לצירוף לינארי, ולכן הם מובאים בשיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)).
- **פתרונות:** כל הפתרונות בשיעור נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/01-vectors-intro.py`). הם אינם פתרונות רשמיים.

**הערות ⚠ על התוכנית**

- ⚠ סעיף 1 בתוכנית (עמ' 3) מפנה לדוגמת המטיילת כ"דוגמא 2" ולדוגמת הקוטביות כ"דוגמה 5". בנספח 2 המטיילת היא אכן דוגמה 2, אבל הקוטביות היא דוגמה 8 (דוגמה 5 שם עוסקת במהירות מטוס ורוח). השיעור מפנה למספרים שבנספח.
- ⚠ בחלק 2 של דוגמה 2 בנספח (החבר שטעה והלך בזווית $74^\circ$) מודפסת התשובה "כחמישה מטרים". בחישוב חוזר מתקבלים כ-$53$ מטר. לכן החלק הזה אינו מובא בשיעור.
- ⚠ בדוגמה 8 התוכנית מתארת את $\mathrm{NH_3}$ כ"פירמידה משולשת שכל מקצועותיה משולשים שווי צלעות". הכוונה כנראה לפאות. הפתרון של ג3 אינו תלוי בכך: הוא משתמש רק בעובדה שגרעיני המימן בקודקודי משולש שווה צלעות, ושהחנקן מחוץ למישור שלהם ובמרחק שווה משלושתם.
