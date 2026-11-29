# שיעור 04: יחסי קטעים והוכחות בווקטורים

| | |
|---|---|
| **מספר השיעור** | 04 (`04-vector-ratios-proofs`) |
| **נושא** | וקטורים, פרק "תלות לינארית ויחידות ההצגה": שימוש ביחידות ההצגה ליחסי קטעים ולהוכחת משפטים |
| **סעיפי התוכנית** | סעיף 10 (המשפט האחרון) בפרק הווקטורים, עמ' 4; דגשים 3, עמ' 5; סעיף 13, עמ' 5. במפת הקורס: 1.2.7 |
| **ידע מקדים** | שיעור 03 ([`03-linear-dependence.md`](03-linear-dependence.md)), ובו יחידות ההצגה; שיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)); שיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)); משפטי גאומטריית המישור מהחטיבה (מפת הקורס, 0.2.2) |
| **זמן משוער** | כ-120 דקות: כ-50 דקות קריאה ודוגמאות, כ-70 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

בשיעור 03 הוכחנו שאם $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים, אפשר להשוות מקדמים. כאן משתמשים בכלי הזה: מוצאים באיזה יחס נקודה מחלקת קטע, ומוכיחים משפטים גאומטריים. את המכפלה הסקלרית (מאונכות ואורכים) מלמדים שיעורים 05–06, את חלוקת קטע ביחס נתון בעזרת קואורדינטות שיעור 07, ואת המצב ההדדי של ישרים שיעור 08. כאן אין קואורדינטות ואין מכפלה סקלרית.

---

## מטרות

בסוף השיעור תדעו:

1. לקרוא יחס קטעים מתוך מקדם: אם $\overrightarrow{AP}=t\cdot\overrightarrow{AB}$, אז $AP:PB=|t|:|1-t|$, ולדעת מה אומר $t$ שלילי או גדול מ-1.
2. למצוא את נקודת החיתוך של שני ישרים בשיטת "שתי הדרכים" ולהסיק ממנה יחסי קטעים.
3. להוכיח בווקטורים את משפטי היסוד: התיכונים במשולש נחתכים ביחס 2:1, אלכסוני מקבילית חוצים זה את זה, וקטע האמצעים במשולש ובטרפז.
4. לחשב את מרכז הכובד של משולש ושל טטראדר, ולהוכיח תכונות שלהם.
5. לכתוב הוכחה וקטורית מסודרת: הגדרת בסיס, הבעה, השוואת מקדמים, מסקנה גאומטרית.

---

## ידע מקדים

משיעור 03 ([`03-linear-dependence.md`](03-linear-dependence.md)):

- **יחידות ההצגה:** אם $\underline{u}$, $\underline{v}$, $\underline{w}$ בלתי תלויים ו-
  $s\underline{u}+t\underline{v}+r\underline{w}=s'\underline{u}+t'\underline{v}+r'\underline{w}$,
  אז $s=s'$, $t=t'$, $r=r'$. במישור: אותו דבר עם שני וקטורים שאינם מקבילים.
- **השוואת מקדמים:** מעבירים הכול לאגף אחד ומשווים לאפס את המקדם של כל וקטור.

משיעור 02 ([`02-linear-combination.md`](02-linear-combination.md)):

- $R$ על הישר $PQ$ אם ורק אם $\overrightarrow{PR}=t\cdot\overrightarrow{PQ}$.
- $P$ במישור $ABC$ אם ורק אם $\overrightarrow{AP}=s\cdot\overrightarrow{AB}+t\cdot\overrightarrow{AC}$.

משיעור 01 ([`01-vectors-intro.md`](01-vectors-intro.md)): חיבור וחיסור וקטורים, והבעה "לפי מסלול", למשל $\overrightarrow{BC}=\overrightarrow{BA}+\overrightarrow{AC}$.

מגאומטריית המישור: אמצע קטע, תיכון (קטע מקודקוד לאמצע הצלע שממול), מקבילית (צלעות נגדיות מקבילות ושוות), טרפז (זוג צלעות מקבילות, "בסיסים").

---

## הסבר מלא

### 1. הרעיון: שתי דרכים לאותה נקודה

נקודה $P$ נמצאת על שני ישרים. אפשר להגיע אליה בשתי דרכים, וכל דרך נותנת הצגה של $\overrightarrow{AP}$ בעזרת אותם וקטורים בלתי תלויים. שתי ההצגות שוות, ולפי יחידות ההצגה המקדמים שווים. זה נותן משוואות לפרמטרים, ומהפרמטרים קוראים את היחסים.

דוגמה בקצרה: במשולש $ABC$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. $M$ אמצע $BC$ ו-$N$ אמצע $AC$. הישרים $AM$ ו-$BN$ נחתכים בנקודה $P$.

- **דרך ראשונה:** $P$ על $AM$, ולכן $\overrightarrow{AP}=s\cdot\overrightarrow{AM}$.
- **דרך שנייה:** $P$ על $BN$, ולכן $\overrightarrow{AP}=\overrightarrow{AB}+t\cdot\overrightarrow{BN}$.

הפרמטרים $s$ ו-$t$ שונים: כל ישר מקבל אות משלו. (שימוש באותה אות לשני הישרים הוא טעות נפוצה.)

### 2. מהמקדם ליחס

נניח $\overrightarrow{AP}=t\cdot\overrightarrow{AB}$ ($P$ על הישר $AB$). אז $\overrightarrow{PB}=\overrightarrow{AB}-\overrightarrow{AP}=(1-t)\cdot\overrightarrow{AB}$. מכאן:

$$AP:PB=|t|:|1-t|.$$

| הערך של $t$ | היכן $P$ | $AP:PB$ |
|---|---|---|
| $t=\frac{1}{2}$ | אמצע $AB$ | $1:1$ |
| $0<t<1$ | בין $A$ ל-$B$ | $t:(1-t)$ |
| $t=\frac{1}{4}$ | בין $A$ ל-$B$ | $1:3$ |
| $t>1$ | מעבר ל-$B$ | $t:(t-1)$ |
| $t<0$ | מעבר ל-$A$ | $(-t):(1-t)$ |

שימו לב: $t$ הוא היחס $AP:AB$ (חלק מכל הקטע), לא $AP:PB$. כש-$\overrightarrow{AP}=\frac{2}{3}\overrightarrow{AB}$, היחס $AP:PB$ הוא $2:1$, לא $2:3$.

### 3. שיטה בארבעה שלבים

1. **בסיס.** בוחרים נקודת מוצא וקובעים וקטורים בלתי תלויים (במשולש ובמקבילית שניים, בפירמידה ובתיבה שלושה). בתיבה $ABCDA'B'C'D'$ מסמנים בדרך כלל $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$, $\underline{w}=\overrightarrow{AA'}$. בכל סעיף כותבים במפורש מהו הבסיס.
2. **הבעה.** מביעים כל נקודה (או וקטור) בעזרת הבסיס, בשיטת המסלול משיעור 01.
3. **שתי הצגות ומשוואות.** כותבים את אותה נקודה בשתי דרכים ומשווים מקדמים.
4. **מסקנה גאומטרית.** מתרגמים את הפרמטרים ליחס, לאמצע או למקביליות, וכותבים את המסקנה במילים.

### 4. משולש: התיכונים

**משפט.** התיכונים במשולש נחתכים בנקודה אחת, ונקודה זו מחלקת כל תיכון ביחס $2:1$ (החלק הארוך ליד הקודקוד).

**הוכחה.** בסימון של סעיף 1: $\overrightarrow{AM}=\frac{1}{2}(\underline{u}+\underline{v})$ ו-$\overrightarrow{BN}=\frac{1}{2}\underline{v}-\underline{u}$.

הדרך הראשונה: $\overrightarrow{AP}=s\cdot\frac{1}{2}(\underline{u}+\underline{v})$. הדרך השנייה:

$$\overrightarrow{AP}=\underline{u}+t\left(\tfrac{1}{2}\underline{v}-\underline{u}\right)=(1-t)\underline{u}+\tfrac{t}{2}\underline{v}.$$

$\underline{u}$ ו-$\underline{v}$ אינם מקבילים, ולכן משווים מקדמים: $\frac{s}{2}=1-t$ ו-$\frac{s}{2}=\frac{t}{2}$. מהשנייה $s=t$, ומהראשונה $\frac{t}{2}=1-t$, כלומר $t=\frac{2}{3}$ ו-$s=\frac{2}{3}$.

לכן $\overrightarrow{AP}=\frac{2}{3}\overrightarrow{AM}$, כלומר $AP:PM=2:1$, ובאותו אופן $BP:PN=2:1$. וקטורית: $\overrightarrow{AP}=\frac{1}{3}(\underline{u}+\underline{v})$.

התיכון השלישי $CL$ ($L$ אמצע $AB$): $\overrightarrow{CL}=\frac{1}{2}\underline{u}-\underline{v}$ ו-$\overrightarrow{CP}=\overrightarrow{AP}-\overrightarrow{AC}=\frac{1}{3}\underline{u}-\frac{2}{3}\underline{v}=\frac{2}{3}\overrightarrow{CL}$. לכן $P$ על $CL$, והיחס שם הוא גם $2:1$. $\blacksquare$

**משפט (קטע האמצעים במשולש).** הקטע המחבר את אמצעי שתי צלעות מקביל לצלע השלישית ושווה למחציתה.

**הוכחה.** $M$ אמצע $AB$ ו-$N$ אמצע $AC$. אז $\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=\frac{1}{2}\overrightarrow{AC}-\frac{1}{2}\overrightarrow{AB}=\frac{1}{2}\overrightarrow{BC}$. $\blacksquare$

### 5. מקבילית ומרובע

**משפט.** אלכסוני מקבילית חוצים זה את זה. ולהפך: מרובע שאלכסוניו חוצים זה את זה הוא מקבילית.

**הוכחה (כיוון ראשון).** במקבילית $ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. אז $\overrightarrow{AC}=\underline{u}+\underline{v}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. נקודת המפגש $P$ של האלכסונים:

$$s(\underline{u}+\underline{v})=\underline{u}+t(\underline{v}-\underline{u})\ \Longrightarrow\ s=1-t,\ s=t\ \Longrightarrow\ s=t=\tfrac{1}{2}.$$

$P$ אמצע שני האלכסונים. $\blacksquare$

**הוכחה (הכיוון ההפוך).** במרובע $ABCD$ האלכסונים נחתכים ב-$M$, כך ש-$\overrightarrow{AM}=\overrightarrow{MC}$ ו-$\overrightarrow{BM}=\overrightarrow{MD}$. אז $\overrightarrow{AB}=\overrightarrow{AM}+\overrightarrow{MB}$ ו-$\overrightarrow{DC}=\overrightarrow{DM}+\overrightarrow{MC}=\overrightarrow{MB}+\overrightarrow{AM}$. שני הווקטורים שווים, ולכן $AB\parallel DC$ והן שוות: $ABCD$ מקבילית. $\blacksquare$

**משפט (נוסחת אמצעי הצלעות הנגדיות; דוגמה 15 בנספח 2).** במרובע $ABCD$, $E$ אמצע $AD$ ו-$F$ אמצע $BC$. אז $\overrightarrow{EF}=\frac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{DC}\right)$.

**הוכחה.** פעמיים מסלול מ-$E$ ל-$F$:
$\overrightarrow{EF}=\overrightarrow{EA}+\overrightarrow{AB}+\overrightarrow{BF}$ ו-$\overrightarrow{EF}=\overrightarrow{ED}+\overrightarrow{DC}+\overrightarrow{CF}$.
מחברים: $2\overrightarrow{EF}=(\overrightarrow{EA}+\overrightarrow{ED})+(\overrightarrow{AB}+\overrightarrow{DC})+(\overrightarrow{BF}+\overrightarrow{CF})$. מכיוון ש-$E$ אמצע $AD$ ו-$F$ אמצע $BC$, הסוגריים הראשון והשלישי אפס. $\blacksquare$

(הוכחה זו אינה צריכה בסיס בלתי תלוי: היא משתמשת רק בחיבור וקטורים.)

### 6. מרכז הכובד

**משולש.** יהיו $X$, $Y$, $Z$ קודקודי משולש, ונתייחס לווקטורי מקום מנקודת מוצא כלשהי $O$ (כותבים $X$ במקום $\overrightarrow{OX}$). אמצע $YZ$ הוא $\frac{1}{2}(Y+Z)$. הנקודה שמחלקת את התיכון מ-$X$ ביחס $2:1$ (מהקודקוד) היא

$$X+\tfrac{2}{3}\left(\tfrac{1}{2}(Y+Z)-X\right)=\tfrac{1}{3}(X+Y+Z).$$

הביטוי סימטרי ב-$X$, $Y$, $Z$, ולכן אותה נקודה מתקבלת בכל אחד משלושת התיכונים. זו **נקודת מפגש התיכונים** (מרכז הכובד), $G=\frac{1}{3}(X+Y+Z)$, וכשנקודת המוצא היא אחד הקודקודים, $\overrightarrow{AG}=\frac{1}{3}(\overrightarrow{AB}+\overrightarrow{AC})$.

**טטראדר (פירמידה משולשת).** ב-$ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$. מרכז הפאה $BCD$ (מפגש תיכוניה) הוא $F_A$, ולפי הנוסחה $\overrightarrow{AF_A}=\frac{1}{3}(\underline{u}+\underline{v}+\underline{w})$. הנקודה $G$ על $AF_A$ שמקיימת $AG:GF_A=3:1$ היא

$$\overrightarrow{AG}=\tfrac{3}{4}\overrightarrow{AF_A}=\tfrac{1}{4}(\underline{u}+\underline{v}+\underline{w}),$$

שהיא "ממוצע" ארבעת הקודקודים: $G=\frac{1}{4}(A+B+C+D)$ (עם $A$ כראשית). משם מקבלים $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}=\underline{0}$, ובגלל הסימטריה אותה נקודה מתקבלת מכל קודקוד (תרגיל ג3).

⚠ התוכנית (נספח 2, דוגמה 13) מדברת על "מרכז הכובד של הטטראדר" ואינה מגדירה אותו. בשיעור הגדרנו אותו כנקודה $G=\frac{1}{4}(A+B+C+D)$ (ממוצע הקודקודים), שהיא גם הנקודה שמחלקת כל קטע מקודקוד למרכז הפאה שממול ביחס $3:1$.

### 7. טרפז

**משפט.** בטרפז $ABCD$ ($AB\parallel DC$) שבו $AB=k\cdot DC$, האלכסונים נחתכים ומתחלקים ביחס $k:1$ (החלק שליד הבסיס $AB$ הוא $k$ חלקים; כש-$k>1$ זה הבסיס הארוך).

**הוכחה.** $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, ולכן $\overrightarrow{DC}=\frac{1}{k}\underline{u}$ (אותו כיוון, ביחס $1:k$ באורך). אז $\overrightarrow{AC}=\underline{v}+\frac{1}{k}\underline{u}$ ו-$\overrightarrow{BD}=\underline{v}-\underline{u}$. מפגש האלכסונים:

$$s\left(\underline{v}+\tfrac{1}{k}\underline{u}\right)=\underline{u}+t(\underline{v}-\underline{u}).$$

מקדם $\underline{v}$: $s=t$. מקדם $\underline{u}$: $\frac{s}{k}=1-t=1-s$, ולכן $s=\frac{k}{k+1}$. אז $AP:PC=s:(1-s)=k:1$, וכך גם $BP:PD=k:1$. $\blacksquare$

במקרה $k=1$ מקבלים מקבילית, והאלכסונים חוצים זה את זה, כמו בסעיף 5.

### 8. תיבה ופירמידה

בתיבה $ABCDA'B'C'D'$ עם $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AD}$, $\underline{w}=\overrightarrow{AA'}$ ווקטורי המקום מ-$A$ הם

$$B=\underline{u},\ D=\underline{v},\ A'=\underline{w},\ C=\underline{u}+\underline{v},\ B'=\underline{u}+\underline{w},\ D'=\underline{v}+\underline{w},\ C'=\underline{u}+\underline{v}+\underline{w}.$$

**אלכסוני התיבה.** האמצע של $AC'$ הוא $\frac{1}{2}(\underline{u}+\underline{v}+\underline{w})$. האמצע של $BD'$ הוא $\frac{1}{2}(\underline{u}+\underline{v}+\underline{w})$, וכך גם של $CA'$ ושל $DB'$. ארבעת אלכסוני התיבה חולקים אמצע משותף (תרגיל ב5).

**חשוב.** לא כל שני ישרים בתיבה נחתכים. אם משווים מקדמים ומקבלים משוואה כמו $0=1$, אין פתרון, והישרים אינם נחתכים (מבדק הבנה, שאלה 6). סיווג ישרים מוצלבים הוא נושא שיעור 08.

### 9. תבנית להוכחה

כשמבקשים "הוכיחו כי $A$, $B$, $C$ על ישר אחד": מביעים שני וקטורים מנקודה משותפת (למשל $\overrightarrow{CE}$ ו-$\overrightarrow{CA'}$), ומראים שאחד הוא כפולה של השני. נקודה משותפת בין שני הווקטורים והכפולה יחד נותנות ישר אחד. כשמבקשים "הוכיחו שנקודות הן קודקודי מקבילית": מראים $\overrightarrow{AB}=\overrightarrow{DC}$. כשמבקשים יחס: מקבלים את הפרמטר ומשתמשים בטבלה שבסעיף 2.

---

## דוגמאות פתורות

### דוגמה 1 [מקורית]: שני ישרים במשולש

במשולש $ABC$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הנקודה $M$ על $BC$ מקיימת $\overrightarrow{BM}=\frac{1}{3}\overrightarrow{BC}$, והנקודה $N$ היא אמצע $AC$. הישרים $AM$ ו-$BN$ נחתכים ב-$P$. מצאו את $AP:PM$ ואת $BP:PN$.

**פתרון.** $\overrightarrow{AM}=\underline{u}+\frac{1}{3}(\underline{v}-\underline{u})=\frac{2}{3}\underline{u}+\frac{1}{3}\underline{v}$, ו-$\overrightarrow{BN}=\frac{1}{2}\underline{v}-\underline{u}$.

דרך ראשונה: $\overrightarrow{AP}=s\overrightarrow{AM}=\frac{2s}{3}\underline{u}+\frac{s}{3}\underline{v}$.
דרך שנייה: $\overrightarrow{AP}=\underline{u}+t\overrightarrow{BN}=(1-t)\underline{u}+\frac{t}{2}\underline{v}$.

משווים מקדמים: $\frac{2s}{3}=1-t$ ו-$\frac{s}{3}=\frac{t}{2}$. מהשנייה $s=\frac{3t}{2}$. מציבים בראשונה: $t=1-t$, ולכן $t=\frac{1}{2}$ ו-$s=\frac{3}{4}$.

מסקנה: $AP:PM=\frac{3}{4}:\frac{1}{4}=3:1$, ו-$BP:PN=\frac{1}{2}:\frac{1}{2}=1:1$ ($P$ אמצע $BN$).

### דוגמה 2 [מקורית]: טרפז

בטרפז $ABCD$ ($AB\parallel DC$) נתון $AB=2\cdot DC$. מצאו באיזה יחס האלכסונים מחלקים זה את זה.

**פתרון.** $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, ו-$\overrightarrow{DC}=\frac{1}{2}\underline{u}$. $\overrightarrow{AC}=\underline{v}+\frac{1}{2}\underline{u}$, $\overrightarrow{BD}=\underline{v}-\underline{u}$.

$s\left(\underline{v}+\frac{1}{2}\underline{u}\right)=\underline{u}+t(\underline{v}-\underline{u})$. מקדם $\underline{v}$: $s=t$. מקדם $\underline{u}$: $\frac{s}{2}=1-t$, ולכן $\frac{t}{2}=1-t$ ו-$t=\frac{2}{3}$.

$AP:PC=\frac{2}{3}:\frac{1}{3}=2:1$ וגם $BP:PD=2:1$. זו התוצאה של משפט הטרפז (סעיף 7) עבור $k=2$.

### דוגמה 3 [בגרות]: מרכז משולש בתיבה

**מקור:** קיץ תשפ"ג (2023), מועד א', שאלון 035572, שאלה 2, סעיף ב (תת-סעיפים 1 ו-2).
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2023/6/HEB/35572.pdf` (עמ' 3 בקובץ).
סעיף א (מאונכות, מכפלה סקלרית) וסעיפים ג–ה (קואורדינטות, ישרים ומישורים) שייכים לשיעורים מאוחרים יותר.

בסרטוט שלפניכם מתוארת הקובייה $ABCDA'B'C'D'$. (בסרטוט קובייה במבט פרספקטיבי: הבסיס $ABCD$ בתחתית ו-$A'B'C'D'$ בראשה. מסומן בו המשולש $BC'D$, שצלעותיו אלכסוני פאות. הסרטוט עצמו אינו מובא כאן.)
נסמן: $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$.

נקודה $E$ היא מפגש התיכונים במשולש $BC'D$.

ב. (1) הביעו את הווקטור $\overrightarrow{CE}$ באמצעות $\underline{u}$, $\underline{v}$ ו-$\underline{w}$.
   (2) הוכיחו כי הנקודות $C$, $E$ ו-$A'$ נמצאות על ישר אחד.

**פתרון.** ווקטורי המקום מ-$A$: $B=\underline{u}$, $D=\underline{v}$, $C=\underline{u}+\underline{v}$, $C'=\underline{u}+\underline{v}+\underline{w}$, $A'=\underline{w}$.

(1) מפגש התיכונים הוא הממוצע של הקודקודים (סעיף 6):

$$\overrightarrow{AE}=\tfrac{1}{3}(B+C'+D)=\tfrac{1}{3}(2\underline{u}+2\underline{v}+\underline{w}).$$

$$\overrightarrow{CE}=\overrightarrow{AE}-\overrightarrow{AC}=\tfrac{1}{3}(2\underline{u}+2\underline{v}+\underline{w})-(\underline{u}+\underline{v})=\tfrac{1}{3}(-\underline{u}-\underline{v}+\underline{w}).$$

(2) $\overrightarrow{CA'}=\overrightarrow{AA'}-\overrightarrow{AC}=\underline{w}-\underline{u}-\underline{v}$. לכן $\overrightarrow{CE}=\frac{1}{3}\overrightarrow{CA'}$.

שני הווקטורים $\overrightarrow{CE}$ ו-$\overrightarrow{CA'}$ יוצאים מאותה נקודה $C$ והאחד כפולה של השני, ולכן $C$, $E$, $A'$ על ישר אחד. $\blacksquare$

תוספת: $\overrightarrow{CE}=\frac{1}{3}\overrightarrow{CA'}$ אומר ש-$CE:EA'=1:2$.

הפתרון נכתב עבור הקורס. הוא אינו פתרון רשמי של משרד החינוך.

### דוגמה 4 [מהתוכנית]: אמצעי מקצועות נגדיים בטטראדר

**מקור:** תוכנית הלימודים, נספח 2, דוגמה 13, עמ' 21 (הדוגמה מסומנת בתוכנית כמובאת מתוך רימון ועמיצור).

הוכיחו כי בטטראדר שלושת הישרים המחברים את אמצעיהם של מקצועות נגדיים (מקצועות שאין להם נקודה משותפת) נפגשים בנקודה אחת. הוכיחו כי נקודה זו היא מרכז הכובד של הטטראדר.

**פתרון.** בטטראדר $ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$ (בלתי תלויים, כי $A$, $B$, $C$, $D$ אינן באותו מישור). שלושת זוגות המקצועות הנגדיים: $AB$ ו-$CD$; $AC$ ו-$BD$; $AD$ ו-$BC$.

- אמצע $AB$: $K=\frac{1}{2}\underline{u}$. אמצע $CD$: $L=\frac{1}{2}(\underline{v}+\underline{w})$. אמצע $KL$: $\frac{1}{4}(\underline{u}+\underline{v}+\underline{w})$.
- אמצע $AC$: $\frac{1}{2}\underline{v}$. אמצע $BD$: $\frac{1}{2}(\underline{u}+\underline{w})$. אמצע הקטע ביניהם: $\frac{1}{4}(\underline{u}+\underline{v}+\underline{w})$.
- אמצע $AD$: $\frac{1}{2}\underline{w}$. אמצע $BC$: $\frac{1}{2}(\underline{u}+\underline{v})$. אמצע הקטע ביניהם: $\frac{1}{4}(\underline{u}+\underline{v}+\underline{w})$.

בשלושת המקרים אמצע הקטע הוא אותה נקודה $G$ עם $\overrightarrow{AG}=\frac{1}{4}(\underline{u}+\underline{v}+\underline{w})$. לכן שלושת הישרים עוברים דרך $G$ ו-$G$ אמצע כל אחד משלושת הקטעים.

לפי סעיף 6, $G$ היא מרכז הכובד של הטטראדר (הממוצע של ארבעת הקודקודים). $\blacksquare$

### דוגמה 5 [מקורית]: מתי קטע מקביל לבסיס

במשולש $ABC$ מסמנים $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$. הנקודה $M$ על $AB$ מקיימת $\overrightarrow{AM}=m\cdot\overrightarrow{AB}$, והנקודה $N$ היא אמצע $AC$. לאילו ערכי $m$ מתקיים $MN\parallel BC$?

**פתרון.** $\overrightarrow{MN}=\frac{1}{2}\underline{v}-m\underline{u}$ ו-$\overrightarrow{BC}=\underline{v}-\underline{u}$. $MN\parallel BC$ אם ורק אם $\overrightarrow{MN}=\lambda\overrightarrow{BC}$:

$$\tfrac{1}{2}\underline{v}-m\underline{u}=\lambda\underline{v}-\lambda\underline{u}.$$

מקדם $\underline{v}$: $\lambda=\frac{1}{2}$. מקדם $\underline{u}$: $m=\lambda=\frac{1}{2}$.

מסקנה: $MN\parallel BC$ רק כש-$m=\frac{1}{2}$, כלומר כש-$M$ אמצע $AB$, ואז $\overrightarrow{MN}=\frac{1}{2}\overrightarrow{BC}$. עבור כל ערך אחר, למשל $m=\frac{1}{3}$, אין $\lambda$ שמתאים לשתי המשוואות, והקטעים אינם מקבילים. זה ההפך של קטע האמצעים: רק החציה נותנת מקביליות.

### דוגמה 6 [מקורית]: חלוקה לשלושה חלקים שווים

במקבילית $ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. $M$ אמצע $BC$ ו-$N$ אמצע $CD$. הישרים $AM$ ו-$AN$ חותכים את האלכסון $BD$ בנקודות $P$ ו-$Q$. הוכיחו ש-$BP=PQ=QD$.

**פתרון.** $\overrightarrow{AM}=\underline{u}+\frac{1}{2}\underline{v}$, $\overrightarrow{AN}=\frac{1}{2}\underline{u}+\underline{v}$, $\overrightarrow{BD}=\underline{v}-\underline{u}$.

**הנקודה $P$:** $s\left(\underline{u}+\frac{1}{2}\underline{v}\right)=\underline{u}+t(\underline{v}-\underline{u})$. מקדם $\underline{u}$: $s=1-t$. מקדם $\underline{v}$: $\frac{s}{2}=t$. לכן $s=2t$, $2t=1-t$, $t=\frac{1}{3}$. כלומר $\overrightarrow{BP}=\frac{1}{3}\overrightarrow{BD}$.

**הנקודה $Q$:** $s\left(\frac{1}{2}\underline{u}+\underline{v}\right)=\underline{u}+t'(\underline{v}-\underline{u})$. מקדם $\underline{v}$: $s=t'$. מקדם $\underline{u}$: $\frac{s}{2}=1-t'$, ולכן $t'=\frac{2}{3}$. כלומר $\overrightarrow{BQ}=\frac{2}{3}\overrightarrow{BD}$.

$BP=\frac{1}{3}BD$, $PQ=\left(\frac{2}{3}-\frac{1}{3}\right)BD=\frac{1}{3}BD$, $QD=\left(1-\frac{2}{3}\right)BD=\frac{1}{3}BD$. $\blacksquare$

---

## תרגול מדורג

### רמה א: בסיסי

**א1 [מקורית].** $P$ נקודה על הישר $AB$ שמקיימת $\overrightarrow{AP}=t\cdot\overrightarrow{AB}$. לכל אחד מהערכים הבאים של $t$ קבעו היכן $P$ ומצאו את $AP:PB$: $t=\frac{1}{4}$, $t=\frac{2}{3}$, $t=\frac{3}{2}$, $t=-\frac{1}{2}$.

**א2 [מקורית].** במקבילית $ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. הנקודה $E$ על $AB$ מקיימת $\overrightarrow{AE}=\frac{1}{3}\overrightarrow{AB}$. הישרים $DE$ ו-$AC$ נחתכים ב-$P$. מצאו את $AP:PC$ ואת $DP:PE$.

**א3 [מקורית].** במשולש $ABC$ ($\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$), $M$ אמצע $BC$ ו-$N$ על $AC$ כך ש-$AN:NC=1:3$. הישרים $AM$ ו-$BN$ נחתכים ב-$P$. מצאו את $AP:PM$ ואת $BP:PN$.

**א4 [מקורית].** במרובע $ABCD$, $M$ אמצע האלכסון $AC$ ו-$N$ אמצע האלכסון $BD$. הוכיחו ש-$\overrightarrow{MN}=\frac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{CD}\right)$. מה אפשר להסיק על המרובע אם $M=N$?

**א5 [מקורית].** במקבילית $ABCD$, $M$ אמצע $AB$ ו-$N$ אמצע $CD$. הוכיחו ש-$AMCN$ מקבילית.

### רמה ב: בינוני

**ב1 [מקורית].** בטרפז $ABCD$ ($AB\parallel DC$) נתון $AB=k\cdot DC$, $k>0$. הוכיחו שהאלכסונים נחתכים בנקודה $P$ שמקיימת $AP:PC=BP:PD=k:1$. בפרט מצאו את היחס כש-$AB=3DC$.

**ב2 [מקורית].** בפירמידה משולשת $ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AC}=\underline{v}$, $\overrightarrow{AD}=\underline{w}$. $M$ אמצע $CD$ ו-$G$ על $BM$ כך ש-$BG:GM=2:1$. הביעו את $\overrightarrow{AG}$ בעזרת $\underline{u}$, $\underline{v}$, $\underline{w}$. הנקודה $T$ על $AG$ מקיימת $AT:TG=3:1$. הביעו את $\overrightarrow{AT}$.

**ב3 [מהתוכנית].** **מקור:** תוכנית הלימודים, נספח 2, דוגמה 15 ("הוכחת תכונות של צורות מישוריות"), עמ' 21–22.
במרובע $ABCD$, $E$ אמצע $AD$ ו-$F$ אמצע $BC$. כמו כן נתון כי $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{DC}$. הוכיחו כי $\overrightarrow{EF}=\frac{1}{2}(\underline{u}+\underline{v})$. איזו מסקנה תוכלו להסיק אם נתון כי המרובע הוא טרפז כך ש-$AB\parallel DC$?

**ב4 [מקורית].** במקבילית $ABCD$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. $M$ אמצע $BC$. הנקודה $N$ על $AB$ מקיימת $\overrightarrow{AN}=k\cdot\overrightarrow{AB}$, $0<k<1$. הישרים $AM$ ו-$DN$ נחתכים ב-$P$.

1. הביעו את $\overrightarrow{AP}$ בשתי דרכים ומצאו, כפונקציה של $k$, את שני הפרמטרים.
2. מצאו את $AP:PM$ כפונקציה של $k$.
3. עבור איזה $k$ הנקודה $P$ היא אמצע $AM$?

**ב5 [מקורית].** הוכיחו כי ארבעת אלכסוני תיבה ($AC'$, $BD'$, $CA'$, $DB'$) חולקים נקודת אמצע משותפת.

### רמה ג: ברמת בגרות

**ג1 [מקורית].** בתיבה $ABCDA'B'C'D'$ נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. $E$ מפגש התיכונים במשולש $A'BD$ ו-$F$ מפגש התיכונים במשולש $CB'D'$. הביעו את $\overrightarrow{AE}$ ו-$\overrightarrow{AF}$, והוכיחו ש-$E$ ו-$F$ על האלכסון $AC'$ ומחלקות אותו לשלושה חלקים שווים: $AE:EF:FC'=1:1:1$.

**ג2 [מקורית].** בטרפז $ABCD$ ($AB\parallel DC$) נתון $AB=3\cdot DC$. האלכסונים נחתכים ב-$P$. הישר שעובר דרך $P$ ומקביל ל-$AB$ חותך את $AD$ ב-$X$ ואת $BC$ ב-$Y$. נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$. מצאו את $\overrightarrow{AP}$, והוכיחו ש-$P$ אמצע $XY$ ומצאו את $\overrightarrow{XY}$ באמצעות $\underline{u}$.

**ג3 [מקורית].** בטטראדר $ABCD$ נגדיר $\overrightarrow{AG}=\frac{1}{4}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$. הוכיחו שלכל אחד מארבעת הקודקודים, $G$ נמצאת על הקטע שמחבר אותו למרכז הפאה שממול, ומחלקת אותו ביחס $3:1$ (מהקודקוד).

---

## פתרונות מפורטים

הפתרונות לתרגילי התוכנית ולדוגמת הבגרות נכתבו עבור הקורס. הם אינם פתרונות רשמיים של משרד החינוך.

### פתרון א1

$PB=(1-t)AB$ ולכן $AP:PB=|t|:|1-t|$.

- $t=\frac{1}{4}$: $P$ בין $A$ ל-$B$. $AP:PB=\frac{1}{4}:\frac{3}{4}=1:3$.
- $t=\frac{2}{3}$: בין $A$ ל-$B$. $\frac{2}{3}:\frac{1}{3}=2:1$.
- $t=\frac{3}{2}$: $t>1$, $P$ מעבר ל-$B$. $AP=\frac{3}{2}AB$, $PB=\frac{1}{2}AB$. $AP:PB=3:1$.
- $t=-\frac{1}{2}$: $t<0$, $P$ מעבר ל-$A$ (בצד הנגדי ל-$B$). $AP=\frac{1}{2}AB$, $PB=\frac{3}{2}AB$. $AP:PB=1:3$.

### פתרון א2

$\overrightarrow{AC}=\underline{u}+\underline{v}$ ו-$\overrightarrow{DE}=\frac{1}{3}\underline{u}-\underline{v}$.

דרך ראשונה: $\overrightarrow{AP}=s(\underline{u}+\underline{v})$. דרך שנייה: $\overrightarrow{AP}=\overrightarrow{AD}+t\overrightarrow{DE}=\frac{t}{3}\underline{u}+(1-t)\underline{v}$.

מקדם $\underline{u}$: $s=\frac{t}{3}$. מקדם $\underline{v}$: $s=1-t$. לכן $\frac{t}{3}=1-t$, $t=\frac{3}{4}$, $s=\frac{1}{4}$.

$AP:PC=\frac{1}{4}:\frac{3}{4}=1:3$. $DP:PE=\frac{3}{4}:\frac{1}{4}=3:1$.

### פתרון א3

$\overrightarrow{AM}=\frac{1}{2}(\underline{u}+\underline{v})$, $\overrightarrow{AN}=\frac{1}{4}\underline{v}$, $\overrightarrow{BN}=\frac{1}{4}\underline{v}-\underline{u}$.

$s\overrightarrow{AM}=\underline{u}+t\overrightarrow{BN}$:
$\frac{s}{2}\underline{u}+\frac{s}{2}\underline{v}=(1-t)\underline{u}+\frac{t}{4}\underline{v}$.

$\frac{s}{2}=1-t$ ו-$\frac{s}{2}=\frac{t}{4}$. לכן $\frac{t}{4}=1-t$, $t=\frac{4}{5}$, $s=\frac{2}{5}$.

$AP:PM=\frac{2}{5}:\frac{3}{5}=2:3$. $BP:PN=\frac{4}{5}:\frac{1}{5}=4:1$.

### פתרון א4

נבחר ראשית כלשהי $O$ ונכתוב נקודות כווקטורי מקום. $M=\frac{1}{2}(A+C)$ ו-$N=\frac{1}{2}(B+D)$.

$$\overrightarrow{MN}=N-M=\tfrac{1}{2}\big((B-A)+(D-C)\big)=\tfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{CD}\right).$$

$M=N$ אם ורק אם $\overrightarrow{AB}+\overrightarrow{CD}=\underline{0}$, כלומר $\overrightarrow{AB}=\overrightarrow{DC}$. אז $ABCD$ מקבילית, והאלכסונים חוצים זה את זה. זה הכיוון ההפוך של משפט המקבילית (סעיף 5).

### פתרון א5

$\overrightarrow{AM}=\frac{1}{2}\overrightarrow{AB}$. $N$ אמצע $CD$ ו-$\overrightarrow{DC}=\overrightarrow{AB}$ (מקבילית), ולכן $\overrightarrow{NC}=\frac{1}{2}\overrightarrow{DC}=\frac{1}{2}\overrightarrow{AB}$.

$\overrightarrow{AM}=\overrightarrow{NC}$, ולכן $AM\parallel NC$ והן שוות באורך (ואינן על ישר אחד, כי $AB\parallel DC$ ו-$AB$ אינו על $DC$). מרובע שבו זוג צלעות נגדיות שוות ומקבילות הוא מקבילית. $AMCN$ מקבילית. $\blacksquare$

### פתרון ב1

הוכחה כללית בסעיף 7 בהסבר. כאן ההצבה: $\overrightarrow{AC}=\underline{v}+\frac{1}{k}\underline{u}$, $\overrightarrow{BD}=\underline{v}-\underline{u}$. מקדם $\underline{v}$: $s=t$. מקדם $\underline{u}$: $\frac{s}{k}=1-t$. לכן $s=\frac{k}{k+1}=t$.

$AP:PC=\frac{k}{k+1}:\frac{1}{k+1}=k:1$, וכך גם $BP:PD=k:1$.

עבור $k=3$: $AP:PC=BP:PD=3:1$, והנקודה $P$ ב-$\frac{3}{4}$ מכל אלכסון.

### פתרון ב2

$\overrightarrow{AM}=\frac{1}{2}(\underline{v}+\underline{w})$ (אמצע $CD$). $\overrightarrow{BM}=\overrightarrow{AM}-\overrightarrow{AB}=\frac{1}{2}(\underline{v}+\underline{w})-\underline{u}$.

$BG=\frac{2}{3}BM$, ולכן

$$\overrightarrow{AG}=\underline{u}+\tfrac{2}{3}\left(\tfrac{1}{2}(\underline{v}+\underline{w})-\underline{u}\right)=\tfrac{1}{3}(\underline{u}+\underline{v}+\underline{w}).$$

$AT:TG=3:1$ אומר $AT=\frac{3}{4}AG$:

$$\overrightarrow{AT}=\tfrac{3}{4}\cdot\tfrac{1}{3}(\underline{u}+\underline{v}+\underline{w})=\tfrac{1}{4}(\underline{u}+\underline{v}+\underline{w}).$$

זו אותה נקודה $G$ של דוגמה 4 (מרכז הכובד של הטטראדר). כאן $G$ של הסעיף הראשון הוא מרכז הפאה $BCD$.

### פתרון ב3 (תוכנית הלימודים, נספח 2, דוגמה 15)

$\overrightarrow{EF}=\overrightarrow{EA}+\overrightarrow{AB}+\overrightarrow{BF}$ ו-$\overrightarrow{EF}=\overrightarrow{ED}+\overrightarrow{DC}+\overrightarrow{CF}$. מחברים:

$$2\overrightarrow{EF}=(\overrightarrow{EA}+\overrightarrow{ED})+(\underline{u}+\underline{v})+(\overrightarrow{BF}+\overrightarrow{CF})=\underline{0}+(\underline{u}+\underline{v})+\underline{0},$$

כי $E$ אמצע $AD$ ו-$F$ אמצע $BC$. לכן $\overrightarrow{EF}=\frac{1}{2}(\underline{u}+\underline{v})$. $\blacksquare$

**מסקנה לטרפז.** כש-$ABCD$ טרפז ו-$AB\parallel DC$, הווקטור $\overrightarrow{DC}$ באותו כיוון של $\overrightarrow{AB}$ (אילו היו בכיוונים מנוגדים, הצלעות $BC$ ו-$AD$ היו נחתכות ו-$ABCD$ לא היה מרובע), כלומר $\underline{v}=c\cdot\underline{u}$ עם $c>0$. אז

$$\overrightarrow{EF}=\tfrac{1+c}{2}\underline{u}.$$

$EF\parallel AB\parallel DC$, ו-$|EF|=\frac{|AB|+|DC|}{2}$: קטע האמצעים בטרפז מקביל לבסיסים ושווה לחצי סכומם. (⚠ ראו "מקורות": התוכנית אינה כותבת במפורש שהכיוונים שווים; זה נובע מכך ש-$ABCD$ מרובע שצלעותיו אינן נחתכות.)

### פתרון ב4

**1.** $\overrightarrow{AM}=\underline{u}+\frac{1}{2}\underline{v}$ ו-$\overrightarrow{DN}=k\underline{u}-\underline{v}$.

דרך ראשונה: $\overrightarrow{AP}=s\underline{u}+\frac{s}{2}\underline{v}$. דרך שנייה: $\overrightarrow{AP}=\overrightarrow{AD}+t\overrightarrow{DN}=tk\underline{u}+(1-t)\underline{v}$.

מקדם $\underline{u}$: $s=tk$. מקדם $\underline{v}$: $\frac{s}{2}=1-t$. מציבים: $\frac{tk}{2}=1-t$, כלומר $t\left(\frac{k}{2}+1\right)=1$:

$$t=\frac{2}{k+2},\qquad s=\frac{2k}{k+2}.$$

**2.** $1-s=\frac{2-k}{k+2}$, ולכן $AP:PM=s:(1-s)=2k:(2-k)$ (חיובי כי $0<k<1$).

**3.** $P$ אמצע $AM$ כש-$s=\frac{1}{2}$: $\frac{2k}{k+2}=\frac{1}{2}$, $4k=k+2$, $k=\frac{2}{3}$.

בדיקה: $k=\frac{2}{3}$ נותן $2k:(2-k)=\frac{4}{3}:\frac{4}{3}=1:1$.

### פתרון ב5

ווקטורי מקום מ-$A$: $A=\underline{0}$, $C'=\underline{u}+\underline{v}+\underline{w}$, $B=\underline{u}$, $D'=\underline{v}+\underline{w}$, $C=\underline{u}+\underline{v}$, $A'=\underline{w}$, $D=\underline{v}$, $B'=\underline{u}+\underline{w}$.

אמצעי $AC'$, $BD'$, $CA'$, $DB'$ הם בהתאמה $\frac{1}{2}(\underline{u}+\underline{v}+\underline{w})$, $\frac{1}{2}(\underline{u}+(\underline{v}+\underline{w}))$, $\frac{1}{2}((\underline{u}+\underline{v})+\underline{w})$ ו-$\frac{1}{2}(\underline{v}+(\underline{u}+\underline{w}))$. כולם $\frac{1}{2}(\underline{u}+\underline{v}+\underline{w})$. ארבעת האלכסונים נפגשים באמצעם. $\blacksquare$

### פתרון ג1

הווקטורים מ-$A$: $A'=\underline{w}$, $B=\underline{u}$, $D=\underline{v}$, $C=\underline{u}+\underline{v}$, $B'=\underline{u}+\underline{w}$, $D'=\underline{v}+\underline{w}$.

$$\overrightarrow{AE}=\tfrac{1}{3}(\underline{w}+\underline{u}+\underline{v}),\qquad \overrightarrow{AF}=\tfrac{1}{3}\big((\underline{u}+\underline{v})+(\underline{u}+\underline{w})+(\underline{v}+\underline{w})\big)=\tfrac{2}{3}(\underline{u}+\underline{v}+\underline{w}).$$

$\overrightarrow{AC'}=\underline{u}+\underline{v}+\underline{w}$, ולכן $\overrightarrow{AE}=\frac{1}{3}\overrightarrow{AC'}$ ו-$\overrightarrow{AF}=\frac{2}{3}\overrightarrow{AC'}$. שתי הנקודות על $AC'$, ו-

$$AE:EF:FC'=\tfrac{1}{3}:\left(\tfrac{2}{3}-\tfrac{1}{3}\right):\left(1-\tfrac{2}{3}\right)=1:1:1.$$

### פתרון ג2

$\overrightarrow{DC}=\frac{1}{3}\underline{u}$, ו-$\overrightarrow{AC}=\underline{v}+\frac{1}{3}\underline{u}$, $\overrightarrow{BD}=\underline{v}-\underline{u}$.

$s\left(\underline{v}+\frac{1}{3}\underline{u}\right)=\underline{u}+t(\underline{v}-\underline{u})$. מקדם $\underline{v}$: $s=t$. מקדם $\underline{u}$: $\frac{s}{3}=1-t$, ולכן $t=\frac{3}{4}$, $s=\frac{3}{4}$.

$$\overrightarrow{AP}=\tfrac{3}{4}\left(\underline{v}+\tfrac{1}{3}\underline{u}\right)=\tfrac{1}{4}\underline{u}+\tfrac{3}{4}\underline{v}.$$

**הנקודה $X$.** $X$ על $AD$: $\overrightarrow{AX}=x\underline{v}$. $\overrightarrow{XP}=\frac{1}{4}\underline{u}+\left(\frac{3}{4}-x\right)\underline{v}$. הישר $XP$ מקביל ל-$AB$, כלומר $\overrightarrow{XP}=\lambda\underline{u}$, ולכן מקדם $\underline{v}$ מתאפס: $x=\frac{3}{4}$ ו-$\overrightarrow{XP}=\frac{1}{4}\underline{u}$.

**הנקודה $Y$.** $\overrightarrow{BC}=\overrightarrow{AC}-\overrightarrow{AB}=\underline{v}-\frac{2}{3}\underline{u}$. $Y$ על $BC$: $\overrightarrow{AY}=\underline{u}+y\left(\underline{v}-\frac{2}{3}\underline{u}\right)$, ו-

$$\overrightarrow{PY}=\overrightarrow{AY}-\overrightarrow{AP}=\left(\tfrac{3}{4}-\tfrac{2y}{3}\right)\underline{u}+\left(y-\tfrac{3}{4}\right)\underline{v}.$$

$PY\parallel AB$ אומר שמקדם $\underline{v}$ אפס: $y=\frac{3}{4}$, ואז $\overrightarrow{PY}=\left(\frac{3}{4}-\frac{1}{2}\right)\underline{u}=\frac{1}{4}\underline{u}$.

$\overrightarrow{XP}=\overrightarrow{PY}=\frac{1}{4}\underline{u}$, ולכן $P$ אמצע $XY$ ו-$\overrightarrow{XY}=\frac{1}{2}\underline{u}$. $\blacksquare$

### פתרון ג3

ב-$A$: $\overrightarrow{AG}=\frac{1}{4}(\underline{u}+\underline{v}+\underline{w})$ עם $\underline{u}=\overrightarrow{AB}$, $\underline{v}=\overrightarrow{AC}$, $\underline{w}=\overrightarrow{AD}$. נסמן ב-$F_V$ את מרכז הפאה שמול הקודקוד $V$.

- **$A$:** $F_A$ מרכז $BCD$: $\overrightarrow{AF_A}=\frac{1}{3}(\underline{u}+\underline{v}+\underline{w})$, ולכן $\overrightarrow{AG}=\frac{3}{4}\overrightarrow{AF_A}$.
- **$B$:** $F_B$ מרכז $ACD$: $\overrightarrow{AF_B}=\frac{1}{3}(\underline{v}+\underline{w})$. $\overrightarrow{BG}=\overrightarrow{AG}-\underline{u}=\frac{1}{4}(-3\underline{u}+\underline{v}+\underline{w})$ ו-$\overrightarrow{BF_B}=\frac{1}{3}(\underline{v}+\underline{w})-\underline{u}=\frac{1}{3}(-3\underline{u}+\underline{v}+\underline{w})$. לכן $\overrightarrow{BG}=\frac{3}{4}\overrightarrow{BF_B}$.
- **$C$:** $F_C$ מרכז $ABD$: $\overrightarrow{AF_C}=\frac{1}{3}(\underline{u}+\underline{w})$. $\overrightarrow{CG}=\frac{1}{4}(\underline{u}-3\underline{v}+\underline{w})$, $\overrightarrow{CF_C}=\frac{1}{3}(\underline{u}-3\underline{v}+\underline{w})$. $\overrightarrow{CG}=\frac{3}{4}\overrightarrow{CF_C}$.
- **$D$:** $F_D$ מרכז $ABC$: $\overrightarrow{AF_D}=\frac{1}{3}(\underline{u}+\underline{v})$. $\overrightarrow{DG}=\frac{1}{4}(\underline{u}+\underline{v}-3\underline{w})$, $\overrightarrow{DF_D}=\frac{1}{3}(\underline{u}+\underline{v}-3\underline{w})$. $\overrightarrow{DG}=\frac{3}{4}\overrightarrow{DF_D}$.

בכל קודקוד $VG=\frac{3}{4}VF_V$, כלומר $VG:GF_V=3:1$. $\blacksquare$

---

## טעויות נפוצות

1. **להשוות מקדמים בלי בסיס בלתי תלוי.** ההשוואה נכונה רק אם $\underline{u}$, $\underline{v}$ (או $\underline{u}$, $\underline{v}$, $\underline{w}$) בלתי תלויים. למשל $\underline{u}$, $\underline{v}$, $\underline{u}+\underline{v}$ תלויים, ושם אותו וקטור נכתב בכמה דרכים (למשל $\underline{u}+\underline{v}=1\cdot\underline{u}+1\cdot\underline{v}=0\cdot\underline{u}+0\cdot\underline{v}+1\cdot(\underline{u}+\underline{v})$), ולכן המקדמים אינם נקבעים. תמיד מציינים: "$\underline{u}$, $\underline{v}$ אינם מקבילים, ולכן מותר להשוות".
2. **לבלבל בין $t$ ליחס.** $\overrightarrow{AP}=\frac{2}{3}\overrightarrow{AB}$ נותן $AP:PB=2:1$, לא $2:3$. כותבים קודם $\overrightarrow{PB}=(1-t)\overrightarrow{AB}$.
3. **אותה אות לשני ישרים.** אם כותבים $\overrightarrow{AP}=s\overrightarrow{AM}$ וגם $\overrightarrow{AP}=\underline{u}+s\overrightarrow{BN}$ מקבלים משוואות שגויות. לכל ישר פרמטר משלו.
4. **לטעות בנקודת המוצא של וקטור.** בבגרות 2023 מועד ב' (שיעור 03, תרגיל ג1) $\underline{w}=\overrightarrow{CD}$ יוצא מ-$C$. כשוקטור לא יוצא מהראשית מוסיפים מסלול: $\overrightarrow{AD}=\underline{v}+\underline{w}$.
5. **"הוכחה" שנשענת על הסרטוט.** "נראה בסרטוט שהנקודות על ישר אחד" אינו נימוק. מראים $\overrightarrow{CE}=\frac{1}{3}\overrightarrow{CA'}$, כלומר שני וקטורים מנקודה משותפת שהאחד כפולה של השני.
6. **לבדוק רק חלק מהמשוואות.** בתיבה יש שלושה וקטורים, ולכן שלוש משוואות. אם שתיים נותנות את הפרמטרים והשלישית לא מתקיימת, הישרים אינם נחתכים.
7. **לשכוח ש-$t$ שלילי או גדול מ-1 הוא חוקי.** נקודת חיתוך של ישרים (לא של קטעים) יכולה להיות מחוץ לקטע. אם השאלה מדברת על קטעים, בודקים אם $0\le t\le 1$.
8. **להניח מה שצריך להוכיח.** כשמוכיחים ש-$ABCD$ מקבילית, אי אפשר להתחיל מ-$\overrightarrow{AB}=\overrightarrow{DC}$. מתחילים ממה שנתון (למשל אלכסונים שחוצים זה את זה) ומגיעים לשוויון.

---

## מבדק הבנה

1. אילו שתי הצגות משווים בשיטת "שתי הדרכים", ומה מבטיח שמותר להשוות מקדמים?
2. נתון $\overrightarrow{AP}=\frac{3}{4}\overrightarrow{AB}$. מצאו את $AP:PB$.
3. נתון $\overrightarrow{AP}=-\frac{1}{2}\overrightarrow{AB}$. היכן $P$, ומה $AP:PB$?
4. $G$ מפגש התיכונים במשולש $ABC$. הביעו את $\overrightarrow{AG}$ בעזרת $\overrightarrow{AB}$ ו-$\overrightarrow{AC}$.
5. הסבירו למה אי אפשר להשוות מקדמים כשמשתמשים בשלושה וקטורים שנמצאים באותו מישור.
6. בתיבה $ABCDA'B'C'D'$ בודקים אם הישרים $AC$ ו-$B'D'$ נחתכים. נסמן $\overrightarrow{AB}=\underline{u}$, $\overrightarrow{AD}=\underline{v}$, $\overrightarrow{AA'}=\underline{w}$. כתבו את שתי ההצגות והראו מה קורה בהשוואת המקדמים.

### תשובות

1. מביעים את אותה נקודה (נקודת החיתוך) כ-$\overrightarrow{AP}$ דרך הישר הראשון ודרך הישר השני. מותר להשוות מקדמים כי הווקטורים בבסיס בלתי תלויים, ולפי יחידות ההצגה (שיעור 03) לכל וקטור יש הצגה אחת בלבד.
2. $\overrightarrow{PB}=\frac{1}{4}\overrightarrow{AB}$, ולכן $AP:PB=\frac{3}{4}:\frac{1}{4}=3:1$.
3. $t<0$, ולכן $P$ מעבר ל-$A$, בצד הנגדי ל-$B$. $AP:PB=\frac{1}{2}:\frac{3}{2}=1:3$.
4. $\overrightarrow{AG}=\frac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$.
5. שלושה וקטורים באותו מישור תלויים, ולכן הצגה אינה יחידה. למשל $\underline{u}$, $\underline{v}$, $\underline{u}+\underline{v}$: אותו וקטור אפשר לכתוב בכמה דרכים, והמקדמים אינם נקבעים, ולכן השוואתם עלולה לתת משוואות שגויות.
6. $\overrightarrow{AP}=s(\underline{u}+\underline{v})$ ו-$\overrightarrow{AP}=\overrightarrow{AB'}+t\overrightarrow{B'D'}=(\underline{u}+\underline{w})+t(\underline{v}-\underline{u})$. מקדם $\underline{u}$: $s=1-t$. מקדם $\underline{v}$: $s=t$. מקדם $\underline{w}$: $0=1$. אין פתרון, ולכן $AC$ ו-$B'D'$ אינם נחתכים. הכיוונים $\underline{u}+\underline{v}$ ו-$\underline{v}-\underline{u}$ אינם מקבילים, ולכן הישרים מוצלבים.

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"ב – חמש יח"ל", משרד החינוך. פרק הווקטורים: סעיף 10 (המשפט "שימוש ביחידות ההצגה למציאת יחסי קטעים ולהוכחת משפטים גאומטריים"), עמ' 4; דגשים 3, עמ' 5; סעיף 13 (שימוש בווקטורים להוכחת משפטים), עמ' 5 (המספר המודפס בתחתית העמוד). הטבלה, "שיטת ארבעת השלבים", ההוכחות והסימון $F_V$ הם של הקורס.
- **נספח 2 לתוכנית:** דוגמה 13 ("יחידות ההצגה", מתוך רימון ועמיצור, תרגיל 42, עמ' 118), עמ' 21 (דוגמה 4 בשיעור). דוגמה 15 ("הוכחת תכונות של צורות מישוריות"), עמ' 21–22 (תרגיל ב3). דוגמה 16 ("הוכחת משפטים בכלים וקטוריים"), עמ' 22: סעיפים 2 (מקבילית), 3 (קטע האמצעים) ו-4 (התיכונים, $2:1$) הובאו בהסבר (סעיפים 4–5). סעיף 1 (התיכון ליתר) וסעיף 5 (הגבהים נפגשים) דורשים מכפלה סקלרית ושייכים לשיעורים 05–06, ולכן לא הובאו.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיף 1.2.7, ידע מקדים 0.2.2, ושורת שיעור 04 בסעיף ג'; רשימת השאלונים והכתובות בסעיף ה'.
- **שאלוני בגרות שצוטטו** (שאלון 035572, אתר משרד החינוך). הובאו רק סעיפים שמתאימים לשיעור:
  - קיץ תשפ"ג (2023), מועד א', שאלה 2 סעיף ב (דוגמה 3): `https://meyda.education.gov.il/sheeloney_bagrut/2023/6/HEB/35572.pdf`
- **על הציטוט:** נוסח השאלה הועתק מקובץ השאלון, והסימון נבדק מול תמונת העמוד. הסרטוט אינו מובא, ובמקומו תיאור במילים. במפת הקורס (סעיף ה') רק שאלה אחת מסומנת כמתאימה לשיעור זה ולא נוצלה בשיעורים קודמים (קיץ תשפ"ג מועד א', שאלה 2 סעיף ב). הסעיף המתאים בקיץ תשפ"ה מועד ב' (שאלה 2 סעיף א) כבר שימש בשיעור 02. לכן ברמות א–ג אין תרגילי בגרות נוספים, והם מקוריים או מהתוכנית.
- **פתרונות:** כל הפתרונות נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/04-vector-ratios-proofs.py`). לא נמצאו פתרונות רשמיים לשאלונים (ראו מפת הקורס), ולכן הפתרון לדוגמה 3 אינו פתרון רשמי.

**הערות ⚠ על התוכנית ועל השיעור**

- ⚠ התוכנית (נספח 2, דוגמה 13) מדברת על "מרכז הכובד של הטטראדר" ואינה מגדירה אותו. הגדרנו אותו כממוצע ארבעת הקודקודים, שהוא גם נקודת החלוקה $3:1$ של כל קטע מקודקוד למרכז הפאה שממול (סעיף 6, ותרגיל ג3).
- ⚠ דוגמה 15 בנספח 2 מדברת על "מרובע $ABCD$" ועל "טרפז כך ש-$AB\parallel DC$", ואינה כותבת במפורש ש-$\overrightarrow{AB}$ ו-$\overrightarrow{DC}$ באותו כיוון. בהוכחה השתמשנו רק בחיבור וקטורים (תקפה לכל ארבע נקודות). במסקנה לטרפז השתמשנו ב-$c>0$: בטרפז, שהוא מרובע שצלעותיו אינן נחתכות, שני הבסיסים $\overrightarrow{AB}$ ו-$\overrightarrow{DC}$ בהכרח באותו כיוון, ולכן זו אינה הנחה נוספת.
- ⚠ דוגמה 15: בחילוץ הטקסט מהקובץ הווקטור $\underline{v}$ התקבל כ-$\overrightarrow{CD}$. בתמונת העמוד כתוב $\overrightarrow{DC}$. הלכנו לפי התמונה, ושם נוסחת התוצאה $\frac{1}{2}(\underline{u}+\underline{v})$ נכונה.
- ⚠ סעיף 13 בתוכנית מדבר על הוכחת "משפטים נוספים שכבר הוכחו בעבר" ואינו מפרט אילו. מפת הקורס (0.2.2, ⚠ P1 ופריט פתוח D1) מציינת שרשימת המשפטים בגאומטריה שמותר לצטט ללא הוכחה לא נקראה. לכן השיעור אינו קובע אילו משפטי מישור מותר לצטט בבחינה: כל ההוכחות בו מלאות ואינן נשענות על רשימה כזאת.
- ⚠ דוגמה 16 בנספח 2 (סעיפים 1 ו-5) דורשת מכפלה סקלרית ואינה נכללת בשיעור זה; היא שייכת לשיעורים 05–06.
- ⚠ בשאלה 6 במבדק ההבנה הישרים $AC$ ו-$B'D'$ בתיבה אינם נחתכים ואינם מקבילים, ולכן הם מוצלבים. סיווג מלא של מצבים הדדיים של ישרים הוא נושא שיעור 08, וכאן נעשה בו שימוש רק כבדיקה.
