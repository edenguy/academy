# שיעור 33: זהויות של סכום זוויות ושל זווית כפולה

| | |
|---|---|
| **מספר השיעור** | 33 (`571-33-trig-identities`) |
| **נושא** | טריגונומטריה במישור, פרק "זהויות טריגונומטריות ויישומן בבעיות בגאומטריה" |
| **סעיפי התוכנית** | תוכנית כיתה י"א, עמ' 22, סעיף 1: הזהויות של $\sin(\alpha\pm\beta)$, $\cos(\alpha\pm\beta)$, $\sin2\alpha$, $\cos2\alpha$, $\sin\alpha\pm\sin\beta$, $\cos\alpha\pm\cos\beta$, ופתרון משוואות מתאימות. במפת הקורס: 4.3.1, 4.3.2 |
| **ידע מקדים** | שיעור 29 ([`571-29-trig-graphs-equations.md`](571-29-trig-graphs-equations.md)) |
| **זמן משוער** | כ-120 דקות: כ-50 דקות קריאה ודוגמאות, כ-70 דקות תרגול |

מספרי העמודים הם המספרים המודפסים בתחתית העמוד בתוכנית הלימודים (ראו "מקורות" בסוף).
השיעור תואם את סעיפי התוכנית שבטבלה. הוא אינו מסמך רשמי של משרד החינוך.

הזהויות נכונות בכל יחידת מידה. בשאלות הגאומטריה הזוויות במעלות, כמו בבחינה. במשוואות התחום נתון ברדיאנים, כמו בשיעור 29.

---

## מטרות

בסוף השיעור תדעו:

1. להשתמש בזהויות של סכום זוויות ושל הפרש זוויות, ולהוכיח אחת מהן.
2. להשתמש בזהויות של זווית כפולה, בשלוש הצורות של $\cos2\alpha$.
3. להפוך סכום של סינוסים או של קוסינוסים למכפלה.
4. לפשט ביטוי ולהוכיח זהות.
5. לפתור משוואה שנפתרת בעזרת זהות, ולהשתמש בזהות בשאלה גאומטרית.

---

## ידע מקדים

משיעורים 28 ו-29:

- מעגל היחידה: הנקודה שמתאימה לזווית $\alpha$ היא $(\cos\alpha,\sin\alpha)$.
- הזהות היסודית: $\sin^2\alpha+\cos^2\alpha=1$.
- $\sin(-\alpha)=-\sin\alpha$, $\cos(-\alpha)=\cos\alpha$, $\sin(90^\circ-\alpha)=\cos\alpha$, $\cos(90^\circ-\alpha)=\sin\alpha$.
- ההבדל בין זהות למשוואה, ופתרון המשוואות הבסיסיות בקטע נתון.

---

## הסבר מלא

### 1. סינוס של סכום אינו סכום של סינוסים

$\sin(30^\circ+60^\circ)=\sin90^\circ=1$, אבל $\sin30^\circ+\sin60^\circ=\dfrac12+\dfrac{\sqrt3}{2}\approx1.37$. אי אפשר "לפתוח סוגריים" בפונקציה טריגונומטרית. הזהויות שבשיעור הזה הן הדרך הנכונה לעשות זאת.

### 2. הזהויות של סכום ושל הפרש

$$\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta$$

$$\sin(\alpha-\beta)=\sin\alpha\cos\beta-\cos\alpha\sin\beta$$

$$\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta$$

$$\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta$$

בסינוס הסימן נשמר. בקוסינוס הסימן מתהפך. ארבע הזהויות כתובות בדף הנוסחאות.

### 3. הוכחה של אחת, והסקה של שלוש

לפי התוכנית מספיק להוכיח אחת מארבע הזהויות, ולהראות איך שלוש האחרות נובעות ממנה.

**הוכחת** $\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta$.

**שרטוט במילים:** מעגל היחידה. $P$ היא הנקודה שמתאימה לזווית $\alpha$, ו-$Q$ הנקודה שמתאימה לזווית $\beta$. מסובבים את המעגל סביב הראשית בזווית $-\beta$. הנקודה $Q$ עוברת ל-$Q'=(1,0)$, והנקודה $P$ עוברת ל-$P'$, שמתאימה לזווית $\alpha-\beta$.

| טענה | נימוק |
|---|---|
| $P=(\cos\alpha,\sin\alpha)$, $Q=(\cos\beta,\sin\beta)$ | הגדרת $\sin$ ו-$\cos$ במעגל היחידה |
| $PQ^2=(\cos\alpha-\cos\beta)^2+(\sin\alpha-\sin\beta)^2$ | משפט פיתגורס (מרחק בין שתי נקודות) |
| $PQ^2=2-2(\cos\alpha\cos\beta+\sin\alpha\sin\beta)$ | פתיחת סוגריים, והזהות היסודית פעמיים |
| $P'=(\cos(\alpha-\beta),\sin(\alpha-\beta))$, $Q'=(1,0)$ | סיבוב בזווית $-\beta$ |
| $P'Q'^2=(\cos(\alpha-\beta)-1)^2+\sin^2(\alpha-\beta)=2-2\cos(\alpha-\beta)$ | משפט פיתגורס, פתיחת סוגריים והזהות היסודית |
| $PQ=P'Q'$ | סיבוב שומר על מרחקים |
| $\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta$ | השוואת שני הביטויים |

**שלוש האחרות.**

- מציבים $-\beta$ במקום $\beta$. $\cos(-\beta)=\cos\beta$ ו-$\sin(-\beta)=-\sin\beta$, ולכן $\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta$.
- $\sin(\alpha+\beta)=\cos\big(90^\circ-(\alpha+\beta)\big)=\cos\big((90^\circ-\alpha)-\beta\big)$. לפי הזהות שהוכחה זה שווה ל-$\cos(90^\circ-\alpha)\cos\beta+\sin(90^\circ-\alpha)\sin\beta=\sin\alpha\cos\beta+\cos\alpha\sin\beta$.
- מציבים $-\beta$ במקום $\beta$ בזהות האחרונה, ומתקבל $\sin(\alpha-\beta)=\sin\alpha\cos\beta-\cos\alpha\sin\beta$.

### 4. זווית כפולה

מציבים $\beta=\alpha$ בזהויות של סכום:

$$\sin2\alpha=2\sin\alpha\cos\alpha$$

$$\cos2\alpha=\cos^2\alpha-\sin^2\alpha$$

מהזהות היסודית מתקבלות עוד שתי צורות:

$$\cos2\alpha=2\cos^2\alpha-1,\qquad\cos2\alpha=1-2\sin^2\alpha$$

בוחרים את הצורה לפי מה שיש בתרגיל: אם מופיע רק $\cos\alpha$, בוחרים בצורה עם $\cos^2\alpha$; אם רק $\sin\alpha$, בצורה עם $\sin^2\alpha$.

**בכיוון ההפוך.** מבודדים את הריבוע:

$$\cos^2\alpha=\frac{1+\cos2\alpha}{2},\qquad\sin^2\alpha=\frac{1-\cos2\alpha}{2}$$

**שימוש איכותי.** הביטוי $k\cdot\sin2\alpha$, עם $k$ חיובי, הוא הגדול ביותר כאשר $\sin2\alpha=1$, כלומר $2\alpha=90^\circ$ ו-$\alpha=45^\circ$. כך אפשר למצוא ערך מקסימלי בלי נגזרת.

### 5. מסכום למכפלה

$$\sin\alpha+\sin\beta=2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}\qquad\sin\alpha-\sin\beta=2\sin\frac{\alpha-\beta}{2}\cos\frac{\alpha+\beta}{2}$$

$$\cos\alpha+\cos\beta=2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}\qquad\cos\alpha-\cos\beta=-2\sin\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$$

ארבע הזהויות כתובות בדף הנוסחאות. הן נובעות מהזהויות של סכום ושל הפרש. למשל, מחברים:

$$\sin(u+v)+\sin(u-v)=2\sin u\cos v$$

ומציבים $u=\dfrac{\alpha+\beta}{2}$ ו-$v=\dfrac{\alpha-\beta}{2}$. אז $u+v=\alpha$ ו-$u-v=\beta$, ומתקבלת הזהות הראשונה.

השימוש העיקרי: מכפלה ששווה לאפס מתפרקת לשתי משוואות בסיסיות.

### 6. משוואות

1. מביאים את כל הביטויים לאותה זווית, בעזרת זווית כפולה, או הופכים סכום למכפלה.
2. מעבירים הכול לאגף אחד.
3. מפרקים לגורמים, או מציבים $t=\sin x$ או $t=\cos x$ ופותרים משוואה ריבועית.
4. פותרים כל משוואה בסיסית בקטע הנתון, כמו בשיעור 29.

**לא מחלקים בביטוי שעשוי להתאפס.** מי שמחלק את $2\sin x\cos x=\sin x$ ב-$\sin x$ מאבד את הפתרונות של $\sin x=0$.

---

## דוגמאות פתורות

### דוגמה 1 [מקורית]: ערכים מדויקים של $75^\circ$ ושל $15^\circ$

מצאו את הערכים המדויקים של $\sin75^\circ$, $\cos75^\circ$ ו-$\cos15^\circ$.

**פתרון.**

$75^\circ=45^\circ+30^\circ$:

$$\sin75^\circ=\sin45^\circ\cos30^\circ+\cos45^\circ\sin30^\circ=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}+\frac{\sqrt2}{2}\cdot\frac12=\frac{\sqrt6+\sqrt2}{4}$$

$$\cos75^\circ=\cos45^\circ\cos30^\circ-\sin45^\circ\sin30^\circ=\frac{\sqrt6-\sqrt2}{4}$$

$15^\circ=90^\circ-75^\circ$, ולכן $\cos15^\circ=\sin75^\circ=\dfrac{\sqrt6+\sqrt2}{4}$.

**השלמה לשיעור 30.** בתרגיל ג1 שם התקבל $\dfrac{h_1}{h_2}=\dfrac{\sqrt6}{2\cos75^\circ}$. עכשיו:

$$\frac{\sqrt6}{2\cdot\frac{\sqrt6-\sqrt2}{4}}=\frac{2\sqrt6}{\sqrt6-\sqrt2}=\frac{2\sqrt6(\sqrt6+\sqrt2)}{6-2}=\frac{12+2\sqrt{12}}{4}=3+\sqrt3$$

### דוגמה 2 [מקורית]: זווית כפולה מתוך ערך אחד

נתון $\sin\alpha=\dfrac35$. מצאו את $\sin2\alpha$ ואת $\cos2\alpha$: א. כאשר $\alpha$ חדה. ב. כאשר $\alpha$ קהה.

**פתרון.**

$\cos^2\alpha=1-\dfrac{9}{25}=\dfrac{16}{25}$.

**א.** $\alpha$ חדה, ולכן $\cos\alpha=\dfrac45$.

$$\sin2\alpha=2\cdot\frac35\cdot\frac45=\frac{24}{25},\qquad\cos2\alpha=1-2\cdot\frac{9}{25}=\frac{7}{25}$$

**ב.** $\alpha$ קהה, ולכן $\cos\alpha=-\dfrac45$.

$$\sin2\alpha=2\cdot\frac35\cdot\left(-\frac45\right)=-\frac{24}{25},\qquad\cos2\alpha=\frac{7}{25}$$

$\cos2\alpha$ לא השתנה, כי בצורה $1-2\sin^2\alpha$ מופיע רק $\sin\alpha$.

### דוגמה 3 [מקורית]: הוכחת זהויות

הוכיחו: א. $(\sin\alpha+\cos\alpha)^2=1+\sin2\alpha$. ב. $\cos^4\alpha-\sin^4\alpha=\cos2\alpha$.

**פתרון.**

**א.**

| טענה | נימוק |
|---|---|
| $(\sin\alpha+\cos\alpha)^2=\sin^2\alpha+2\sin\alpha\cos\alpha+\cos^2\alpha$ | פתיחת סוגריים |
| $=1+2\sin\alpha\cos\alpha$ | הזהות היסודית |
| $=1+\sin2\alpha$ | זווית כפולה |

**ב.**

| טענה | נימוק |
|---|---|
| $\cos^4\alpha-\sin^4\alpha=(\cos^2\alpha-\sin^2\alpha)(\cos^2\alpha+\sin^2\alpha)$ | הפרש ריבועים |
| $=(\cos^2\alpha-\sin^2\alpha)\cdot1$ | הזהות היסודית |
| $=\cos2\alpha$ | זווית כפולה |

### דוגמה 4 [מקורית]: משוואה עם פירוק לגורמים

פתרו בקטע $[0,2\pi]$: $\sin2x=\sin x$.

**פתרון.**

$$2\sin x\cos x-\sin x=0\quad\Longrightarrow\quad\sin x\,(2\cos x-1)=0$$

$\sin x=0$: $x=0$, $x=\pi$, $x=2\pi$.

$\cos x=\dfrac12$: $x=\dfrac{\pi}{3}$, $x=\dfrac{5\pi}{3}$.

חמישה פתרונות: $0$, $\dfrac{\pi}{3}$, $\pi$, $\dfrac{5\pi}{3}$, $2\pi$.

### דוגמה 5 [מקורית]: משוואה ריבועית ב-$\sin x$

פתרו בקטע $[0,2\pi]$: $\cos2x+3\sin x=2$.

**פתרון.**

במשוואה מופיע $\sin x$, ולכן בוחרים $\cos2x=1-2\sin^2x$:

$$1-2\sin^2x+3\sin x-2=0\quad\Longrightarrow\quad2\sin^2x-3\sin x+1=0$$

מציבים $t=\sin x$: $2t^2-3t+1=0$, ולכן $t=1$ או $t=\dfrac12$.

$\sin x=1$: $x=\dfrac{\pi}{2}$.

$\sin x=\dfrac12$: $x=\dfrac{\pi}{6}$, $x=\dfrac{5\pi}{6}$.

### דוגמה 6 [בגרות]: זהות בתוך שאלת משולש

**מקור:** קיץ תשפ"ה (2025), מועד א', שאלון 035571, שאלה 5, סעיף ב.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2025/6/HEB/35571.pdf` (עמ' 6 בקובץ).

במשולש שווה שוקיים $ABC$ ($AC=AB$) חסום מעגל שמרכזו בנקודה $O$ ורדיוסו $r$ (ראו סרטוט). נסמן: $\sphericalangle ACB=2\alpha$.

א. (1) הביעו באמצעות $r$ ו-$\alpha$ את אורך הקטע $CO$.

(2) הביעו באמצעות $r$ ו-$\alpha$ את אורך הצלע $AC$.

נתון כי אורך הצלע $AC$ גדול פי $\sqrt3$ מאורך הקטע $CO$.

ב. מצאו את הערך של $\alpha$.

**שרטוט במילים** (הסרטוט שבשאלון מתואר כאן ואינו מועתק): משולש שקודקודו $A$ למעלה, $C$ למטה משמאל ו-$B$ למטה מימין. בתוך המשולש מעגל שנוגע בשלוש הצלעות, ומרכזו $O$. מסורטטים הקטעים $AO$, $CO$ ו-$BO$.

**פתרון.**

סעיף א נפתר בשיעור 28: $CO=\dfrac{r}{\sin\alpha}$ ו-$AC=\dfrac{r}{\tan\alpha\cdot\cos2\alpha}$.

**ב.** $AC=\sqrt3\cdot CO$:

$$\frac{r}{\tan\alpha\cos2\alpha}=\frac{\sqrt3\,r}{\sin\alpha}$$

$\dfrac{1}{\tan\alpha}=\dfrac{\cos\alpha}{\sin\alpha}$. מכפילים את שני האגפים ב-$\dfrac{\sin\alpha}{r}$, שאינו אפס:

$$\frac{\cos\alpha}{\cos2\alpha}=\sqrt3\quad\Longrightarrow\quad\cos\alpha=\sqrt3\cos2\alpha$$

מופיע $\cos\alpha$, ולכן בוחרים $\cos2\alpha=2\cos^2\alpha-1$:

$$2\sqrt3\cos^2\alpha-\cos\alpha-\sqrt3=0$$

$$\cos\alpha=\frac{1\pm\sqrt{1+24}}{4\sqrt3}=\frac{1\pm5}{4\sqrt3}$$

$\cos\alpha=\dfrac{6}{4\sqrt3}=\dfrac{\sqrt3}{2}$ או $\cos\alpha=-\dfrac{1}{\sqrt3}$. הזווית $2\alpha$ היא זווית בסיס במשולש שווה שוקיים, ולכן $\alpha$ חדה ו-$\cos\alpha>0$.

$$\alpha=30^\circ$$

סעיפים ג–ד של השאלה נפתרו בשיעור 31.

---

## תרגול מדורג

פתרו לבד, ורק אחר כך בדקו בפתרונות המפורטים. תשובות לא מדויקות מעוגלות לשתי ספרות אחרי הנקודה.

### רמה א: בסיסי

**א1 [מקורית].** מצאו את הערך המדויק של $\sin15^\circ$.

**א2 [מקורית].** חשבו בלי מחשבון: א. $\sin40^\circ\cos20^\circ+\cos40^\circ\sin20^\circ$. ב. $\cos70^\circ\cos10^\circ+\sin70^\circ\sin10^\circ$.

**א3 [מקורית].** $\alpha$ חדה ו-$\cos\alpha=\dfrac{5}{13}$. מצאו את $\sin2\alpha$ ואת $\cos2\alpha$.

**א4 [מקורית].** חשבו בלי מחשבון: א. $2\sin15^\circ\cos15^\circ$. ב. $\cos^222.5^\circ-\sin^222.5^\circ$. ג. $1-2\sin^215^\circ$.

### רמה ב: בינוני

**ב1 [מקורית].** הוכיחו: $\sin(\alpha+\beta)\cdot\sin(\alpha-\beta)=\sin^2\alpha-\sin^2\beta$.

**ב2 [מקורית].** פתרו בקטע $[0,2\pi]$: $\cos2x=\cos x$.

**ב3 [מקורית].** פתרו בקטע $[0,\pi]$: $\sin3x+\sin x=0$.

**ב4 [מקורית].** א. הוכיחו: $\sin x+\cos x=\sqrt2\sin\left(x+\dfrac{\pi}{4}\right)$. ב. מהו הערך הגדול ביותר של $\sin x+\cos x$? ג. פתרו בקטע $[0,2\pi]$: $\sin x+\cos x=1$.

**ב5 [מקורית].** במשולש ישר זווית אורך היתר $10$, ואחת הזוויות החדות היא $\alpha$.

א. הוכיחו ששטח המשולש הוא $25\sin2\alpha$.

ב. מהו השטח הגדול ביותר, ובאיזו זווית הוא מתקבל?

ג. מצאו את $\alpha$ כאשר השטח הוא $12.5$.

### רמה ג: ברמת בגרות

**ג1 [בגרות].**
**מקור:** קיץ תשפ"ד (2024), מועד א', שאלון 035571, שאלה 5, סעיף ב.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2024/6/HEB/35571.pdf` (עמ' 5 בקובץ).

במשולש $ABC$, $BD$ הוא תיכון לצלע $AC$. הנקודה $E$ נמצאת על הצלע $BC$. $BD$ ו-$AE$ נחתכים בנקודה $P$ (ראו סרטוט). נתון: $BP=3\cdot PD$. נסמן: $AB=k$, $\sphericalangle BAP=\alpha$, $\sphericalangle ABP=\beta$, $\alpha<\beta$.

א. הביעו באמצעות $\alpha$, $\beta$ ו-$k$ את אורכי הקטעים $AP$ ו-$BP$.

נתון כי $AE$ ו-$BD$ מאונכים זה לזה, וכי שטח המשולש $ABD$ הוא $\dfrac14k^2$.

ב. מצאו את גודל הזווית $\alpha$.

**שרטוט במילים** (מתואר, לא מועתק): משולש שקודקודו $A$ למעלה משמאל, $B$ למטה משמאל ו-$C$ למטה מימין. $D$ על הצלע $AC$ ו-$E$ על הצלע $BC$. הקטעים $BD$ ו-$AE$ נחתכים בנקודה $P$ שבתוך המשולש.

**ג2 [בגרות].**
**מקור:** חורף תשפ"ה (2025), שאלון 035571, שאלה 5.
קובץ השאלון: `https://meyda.education.gov.il/sheeloney_bagrut/2025/1/HEB/35571.pdf` (עמ' 5 בקובץ).

נתון מעגל שמרכזו $O$ ורדיוסו $R$. מן הנקודה $A$ העבירו שני ישרים $AB$ ו-$AC$ המשיקים למעגל. הנקודה $E$ היא נקודת ההשקה של הישר $AC$ למעגל, כמתואר בסרטוט. נתון: $BO\perp AO$, $AE=CE$. נסמן ב-$2\beta$ את הזווית $BAC$.

א. הביעו באמצעות $R$ ו-$\beta$ את האורך של $AB$.

נתון כי האורך של $AB$ הוא $2.5R$, והזווית $BAC$ היא זווית חדה.

ב. מצאו את הערך של $\beta$.

ג. מצאו את היחס בין שטח המשולש $ABC$ ובין שטח המשולש $AOB$.

נתון כי האורך של רדיוס המעגל החוסם את המשולש $ABC$ הוא $8$.

ד. מצאו את הערך של $R$.

**שרטוט במילים** (מתואר, לא מועתק): משולש $ABC$. $A$ למטה משמאל, $C$ למטה מימין ו-$B$ למעלה. המעגל שמרכזו $O$ משיק לצלע $AB$ בנקודה שבין $A$ ל-$B$, ומשיק לצלע $AC$ בנקודה $E$. המעגל אינו חסום במשולש: הצלע $BC$ חותכת אותו, וחלק ממנו נמצא מחוץ למשולש. הקטעים $BO$ ו-$AO$ מסורטטים בקו מקווקו.

**ג3 [מקורית].** במשולש שווה שוקיים אורך כל שוק $b$ וזווית הראש $2\alpha$.

א. חשבו את שטח המשולש בשתי דרכים: לפי שתי צלעות והזווית שביניהן, ולפי בסיס וגובה. הסיקו מכך את הזהות $\sin2\alpha=2\sin\alpha\cos\alpha$ לזווית חדה $\alpha$.

ב. באיזו זווית ראש השטח הוא הגדול ביותר?

ג. נתון $b=10$ ושטח המשולש $30$. מצאו את שתי האפשרויות לזווית הראש, ואת אורך הבסיס בכל אחת.

---

## פתרונות מפורטים

הפתרונות לתרגילי הבגרות נכתבו עבור הקורס. הם אינם פתרונות רשמיים של משרד החינוך.

### פתרון א1

$15^\circ=45^\circ-30^\circ$:

$$\sin15^\circ=\sin45^\circ\cos30^\circ-\cos45^\circ\sin30^\circ=\frac{\sqrt6-\sqrt2}{4}$$

### פתרון א2

א. $\sin(40^\circ+20^\circ)=\sin60^\circ=\dfrac{\sqrt3}{2}$.

ב. $\cos(70^\circ-10^\circ)=\cos60^\circ=\dfrac12$.

### פתרון א3

$\sin^2\alpha=1-\dfrac{25}{169}=\dfrac{144}{169}$, ו-$\alpha$ חדה, ולכן $\sin\alpha=\dfrac{12}{13}$.

$$\sin2\alpha=2\cdot\frac{12}{13}\cdot\frac{5}{13}=\frac{120}{169},\qquad\cos2\alpha=2\cdot\frac{25}{169}-1=-\frac{119}{169}$$

$\cos2\alpha$ שלילי: $\alpha\approx67.38^\circ$, ולכן $2\alpha$ קהה.

### פתרון א4

א. $\sin30^\circ=\dfrac12$.

ב. $\cos45^\circ=\dfrac{\sqrt2}{2}$.

ג. $\cos30^\circ=\dfrac{\sqrt3}{2}$.

### פתרון ב1

| טענה | נימוק |
|---|---|
| $\sin(\alpha+\beta)\sin(\alpha-\beta)=(\sin\alpha\cos\beta+\cos\alpha\sin\beta)(\sin\alpha\cos\beta-\cos\alpha\sin\beta)$ | זהויות הסכום וההפרש |
| $=\sin^2\alpha\cos^2\beta-\cos^2\alpha\sin^2\beta$ | הפרש ריבועים |
| $=\sin^2\alpha(1-\sin^2\beta)-(1-\sin^2\alpha)\sin^2\beta$ | הזהות היסודית |
| $=\sin^2\alpha-\sin^2\beta$ | פתיחת סוגריים; המחוברים $\sin^2\alpha\sin^2\beta$ מתבטלים |

### פתרון ב2

$2\cos^2x-1=\cos x$, כלומר $2\cos^2x-\cos x-1=0$. מציבים $t=\cos x$: $t=1$ או $t=-\dfrac12$.

$\cos x=1$: $x=0$, $x=2\pi$.

$\cos x=-\dfrac12$: $x=\dfrac{2\pi}{3}$, $x=\dfrac{4\pi}{3}$.

### פתרון ב3

מסכום למכפלה, עם $\alpha=3x$ ו-$\beta=x$:

$$\sin3x+\sin x=2\sin2x\cos x=0$$

$\sin2x=0$: $2x=0,\ \pi,\ 2\pi$, כלומר $x=0$, $x=\dfrac{\pi}{2}$, $x=\pi$.

$\cos x=0$: $x=\dfrac{\pi}{2}$, שכבר התקבל.

שלושה פתרונות: $0$, $\dfrac{\pi}{2}$, $\pi$.

### פתרון ב4

**א.** $\sqrt2\sin\left(x+\dfrac{\pi}{4}\right)=\sqrt2\left(\sin x\cdot\dfrac{\sqrt2}{2}+\cos x\cdot\dfrac{\sqrt2}{2}\right)=\sin x+\cos x$.

**ב.** הערך הגדול ביותר של סינוס הוא $1$, ולכן הערך הגדול ביותר של $\sin x+\cos x$ הוא $\sqrt2$.

**ג.** $\sin\left(x+\dfrac{\pi}{4}\right)=\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2}$.

$x+\dfrac{\pi}{4}=\dfrac{\pi}{4}+2\pi k$ או $x+\dfrac{\pi}{4}=\dfrac{3\pi}{4}+2\pi k$, כלומר $x=2\pi k$ או $x=\dfrac{\pi}{2}+2\pi k$.

בקטע $[0,2\pi]$: $x=0$, $x=\dfrac{\pi}{2}$, $x=2\pi$.

### פתרון ב5

**א.** הניצבים הם $10\sin\alpha$ ו-$10\cos\alpha$:

$$S=\frac12\cdot10\sin\alpha\cdot10\cos\alpha=50\sin\alpha\cos\alpha=25\sin2\alpha$$

**ב.** השטח הגדול ביותר מתקבל כאשר $\sin2\alpha=1$: $\alpha=45^\circ$ ו-$S=25$.

**ג.** $25\sin2\alpha=12.5$, ולכן $\sin2\alpha=\dfrac12$. $2\alpha$ בין $0^\circ$ ל-$180^\circ$, ולכן $2\alpha=30^\circ$ או $2\alpha=150^\circ$.

$\alpha=15^\circ$ או $\alpha=75^\circ$. אלה שתי הזוויות החדות של אותו משולש.

### פתרון ג1 (קיץ תשפ"ד 2024 מועד א', שאלה 5 סעיף ב)

סעיף א נפתר בשיעור 30: $AP=\dfrac{k\sin\beta}{\sin(\alpha+\beta)}$ ו-$BP=\dfrac{k\sin\alpha}{\sin(\alpha+\beta)}$.

**ב.** $AE\perp BD$, ולכן $\sphericalangle APB=90^\circ$ ו-$\alpha+\beta=90^\circ$. מכאן $\sin(\alpha+\beta)=1$ ו-$\sin\beta=\cos\alpha$:

$$AP=k\cos\alpha,\qquad BP=k\sin\alpha$$

$BP=3\cdot PD$, ולכן $PD=\dfrac{BP}{3}$ ו-$BD=\dfrac43BP=\dfrac43k\sin\alpha$.

במשולש $ABD$, $AP$ הוא הגובה לצלע $BD$:

$$S_{ABD}=\frac12\cdot BD\cdot AP=\frac12\cdot\frac43k\sin\alpha\cdot k\cos\alpha=\frac23k^2\sin\alpha\cos\alpha=\frac13k^2\sin2\alpha$$

$$\frac13k^2\sin2\alpha=\frac14k^2\quad\Longrightarrow\quad\sin2\alpha=\frac34$$

$2\alpha\approx48.59^\circ$ או $2\alpha\approx131.41^\circ$. נתון $\alpha<\beta$ ו-$\alpha+\beta=90^\circ$, ולכן $\alpha<45^\circ$ ו-$2\alpha<90^\circ$.

$$\alpha\approx24.30^\circ$$

סעיפים ג–ד של השאלה אינם מובאים בקורס (ראו הערות ⚠).

### פתרון ג2 (חורף תשפ"ה 2025, שאלה 5)

**א.** שני משיקים למעגל שיוצאים מאותה נקודה: הקטע שמחבר את הנקודה למרכז חוצה את הזווית שביניהם (שיעור 20). לכן $\sphericalangle OAB=\sphericalangle OAC=\beta$.

הרדיוס לנקודת ההשקה מאונך למשיק, ולכן $OE\perp AC$ ו-$OE=R$. במשולש ישר הזווית $AEO$:

$$\sin\beta=\frac{R}{AO}\quad\Longrightarrow\quad AO=\frac{R}{\sin\beta}$$

במשולש $AOB$ הזווית ב-$O$ ישרה ($BO\perp AO$), ו-$AB$ הוא היתר:

$$\cos\beta=\frac{AO}{AB}\quad\Longrightarrow\quad AB=\frac{AO}{\cos\beta}=\frac{R}{\sin\beta\cos\beta}=\frac{2R}{\sin2\beta}$$

**ב.** $\dfrac{2R}{\sin2\beta}=2.5R$, ולכן $\sin2\beta=0.8$. הזווית $2\beta$ חדה:

$$2\beta\approx53.13^\circ\quad\Longrightarrow\quad\beta\approx26.57^\circ$$

**ג.** במשולש $AOB$, המרחק של $O$ מהישר $AB$ הוא $R$, כי $AB$ משיק למעגל. לכן $S_{AOB}=\dfrac12\cdot AB\cdot R$.

במשולש $AEO$: $AE=\dfrac{R}{\tan\beta}$, ולכן $AC=2AE=\dfrac{2R}{\tan\beta}$.

$$S_{ABC}=\frac12\cdot AB\cdot AC\cdot\sin2\beta$$

$$\frac{S_{ABC}}{S_{AOB}}=\frac{AC\cdot\sin2\beta}{R}=\frac{2\sin2\beta}{\tan\beta}=\frac{2\cdot2\sin\beta\cos\beta\cdot\cos\beta}{\sin\beta}=4\cos^2\beta$$

$2\beta$ חדה ו-$\sin2\beta=0.8$, ולכן $\cos2\beta=\sqrt{1-0.64}=0.6$.

$$\cos^2\beta=\frac{1+\cos2\beta}{2}=0.8\quad\Longrightarrow\quad\frac{S_{ABC}}{S_{AOB}}=4\cdot0.8=3.2$$

**ד.** לפי משפט הסינוסים במשולש $ABC$, עם רדיוס המעגל החוסם (שיעור 30):

$$\frac{BC}{\sin2\beta}=2\cdot8\quad\Longrightarrow\quad BC=16\cdot0.8=12.8$$

$\sin^2\beta=1-0.8=0.2$, ולכן $\tan^2\beta=\dfrac{0.2}{0.8}=\dfrac14$ ו-$\tan\beta=\dfrac12$. מכאן $AC=4R$.

לפי משפט הקוסינוסים במשולש $ABC$ (שיעור 31):

$$BC^2=(2.5R)^2+(4R)^2-2\cdot2.5R\cdot4R\cdot0.6=6.25R^2+16R^2-12R^2=10.25R^2$$

$$10.25R^2=12.8^2\quad\Longrightarrow\quad R=\frac{12.8}{\sqrt{10.25}}\approx4.00$$

הערך אינו $4$ בדיוק: $R=\dfrac{25.6}{\sqrt{41}}\approx3.998$.

### פתרון ג3

**א.** לפי שתי צלעות והזווית שביניהן: $S=\dfrac12b^2\sin2\alpha$.

הגובה לבסיס חוצה את זווית הראש ואת הבסיס. מחצית הבסיס היא $b\sin\alpha$ והגובה $b\cos\alpha$:

$$S=\frac12\cdot2b\sin\alpha\cdot b\cos\alpha=b^2\sin\alpha\cos\alpha$$

משווים: $\dfrac12b^2\sin2\alpha=b^2\sin\alpha\cos\alpha$, ולכן $\sin2\alpha=2\sin\alpha\cos\alpha$. ההוכחה הזאת מתאימה רק ל-$0^\circ<\alpha<90^\circ$, כי $2\alpha$ היא זווית במשולש.

**ב.** $S=\dfrac12b^2\sin2\alpha$ הוא הגדול ביותר כאשר $\sin2\alpha=1$, כלומר זווית הראש $90^\circ$.

**ג.** $\dfrac12\cdot100\cdot\sin2\alpha=30$, ולכן $\sin2\alpha=0.6$.

$2\alpha\approx36.87^\circ$ או $2\alpha\approx143.13^\circ$. שתיהן אפשריות כזווית ראש.

הבסיס הוא $2b\sin\alpha=20\sin\alpha$:

- $\alpha\approx18.43^\circ$: הבסיס $\approx6.32$.
- $\alpha\approx71.57^\circ$: הבסיס $\approx18.97$.

---

## טעויות נפוצות

1. **"פתיחת סוגריים".** $\sin(\alpha+\beta)\ne\sin\alpha+\sin\beta$ ו-$\sin2\alpha\ne2\sin\alpha$.
2. **סימן שגוי בקוסינוס.** ב-$\cos(\alpha+\beta)$ יש מינוס, וב-$\cos(\alpha-\beta)$ יש פלוס.
3. **חלוקה בביטוי שעשוי להתאפס.** מעבירים אגף ומפרקים לגורמים.
4. **בחירה לא נוחה של צורת $\cos2\alpha$.** בוחרים את הצורה שמשאירה פונקציה אחת.
5. **שכחת הסימן של $\cos\alpha$.** כש-$\sin\alpha$ נתון, הסימן של $\cos\alpha$ נקבע לפי הרביע.
6. **שכחת הפתרון השני של $\sin2\alpha=c$.** בין $0^\circ$ ל-$180^\circ$ יש שני ערכים של $2\alpha$, ובודקים את שניהם מול הנתונים.

---

## מבדק הבנה

ענו בלי להציץ, ואז פתחו את התשובה.

**1.** האם $\cos(\alpha+\beta)=\cos\alpha+\cos\beta$ היא זהות?

<details>
<summary>תשובה</summary>

לא. למשל ב-$\alpha=\beta=0^\circ$: אגף שמאל $1$, ואגף ימין $2$.

</details>

**2.** מה הערך של $\cos20^\circ\cos40^\circ-\sin20^\circ\sin40^\circ$?

<details>
<summary>תשובה</summary>

$\cos(20^\circ+40^\circ)=\cos60^\circ=\dfrac12$.

</details>

**3.** נתון $\cos\alpha=\dfrac13$. מהו $\cos2\alpha$?

<details>
<summary>תשובה</summary>

$\cos2\alpha=2\cdot\dfrac19-1=-\dfrac79$.

</details>

**4.** באיזו זווית חדה $\alpha$ הביטוי $8\sin2\alpha$ הוא הגדול ביותר, ומה ערכו?

<details>
<summary>תשובה</summary>

ב-$\alpha=45^\circ$. ערכו $8$.

</details>

**5.** למה אסור לחלק את המשוואה $\sin2x=\sin x$ ב-$\sin x$?

<details>
<summary>תשובה</summary>

כי $\sin x$ עשוי להיות אפס, והחלוקה מאבדת את הפתרונות $x=0$, $x=\pi$, $x=2\pi$.

</details>

**6.** כתבו את $\cos5x+\cos x$ כמכפלה.

<details>
<summary>תשובה</summary>

$2\cos3x\cos2x$.

</details>

---

## מקורות

- **תוכנית הלימודים:** "תוכנית כיתה י"א – חמש יח"ל", משרד החינוך. פרק "זהויות טריגונומטריות ויישומן בבעיות בגאומטריה", עמ' 22 (המספר המודפס בתחתית העמוד), סעיף 1. משם: רשימת הזהויות, "פתרון משוואות מתאימות", וההנחיה שמספיק להוכיח אחת מארבע הזהויות של סינוס או קוסינוס של סכום והפרש ולהראות איך שלוש האחרות נובעות ממנה. לפי התוכנית, מטרת הלימוד אינה שיפור המיומנות הטכנית, אלא תשתית להוכחת הנגזרת של פונקציית הסינוס ולפישוט פונקציות לצורך חקירה. השימוש האיכותי ב-$k\cdot\sin2\alpha$ הוא מתוכנית כיתה י', עמ' 17. הניסוחים, הדוגמאות וסדר ההצגה הם של הקורס.
- **פריסת ההוראה לשנת תשפ"ז:** עמ' 2 בקובץ הפריסה: שימוש בזהויות ומשוואות טריגונומטריות בסיסיות.
- **מפת הקורס:** [`../00-course-map.md`](../00-course-map.md), סעיפים 4.3.1 ו-4.3.2 ושורת שיעור 33 בסעיף ג'; רשימת השאלונים והכתובות בסעיף ה'.
- **דף הנוסחאות:** "נוסחאון מתמטיקה, 5 יחידות לימוד", עמ' 2, בחלק "טריגונומטרייה וגאומטרייה". משם: ארבע הזהויות של סכום ושל הפרש, $\sin2\alpha$, שלוש הצורות של $\cos2\alpha$, וארבע הזהויות של סכום למכפלה. הזהות היסודית והנוסחאות ל-$\cos^2\alpha$ ול-$\sin^2\alpha$ אינן כתובות בדף.
- **שאלוני בגרות שצוטטו** (שאלון 035571, אתר משרד החינוך). בכל שאלה הובאו רק הסעיפים שמתאימים לשיעור:
  - קיץ תשפ"ה (2025) מועד א', שאלה 5 סעיף ב (דוגמה 6; סעיף א הובא כרקע): `https://meyda.education.gov.il/sheeloney_bagrut/2025/6/HEB/35571.pdf`
  - קיץ תשפ"ד (2024) מועד א', שאלה 5 סעיף ב (תרגיל ג1; סעיף א הובא כרקע): `https://meyda.education.gov.il/sheeloney_bagrut/2024/6/HEB/35571.pdf`
  - חורף תשפ"ה (2025), שאלה 5, כל הסעיפים (תרגיל ג2): `https://meyda.education.gov.il/sheeloney_bagrut/2025/1/HEB/35571.pdf`
- **על הציטוט:** השאלות נמסרו לפי קובצי השאלונים, בנוסח קרוב למקור. הנתונים והסימונים לא שונו. הסרטוטים שבשאלונים מתוארים במילים ואינם מועתקים.
- **שאלות מקוריות:** דוגמאות 1–5 ותרגילים א1–א4, ב1–ב5 ו-ג3 נכתבו עבור הקורס.
- **פתרונות:** כל הפתרונות נכתבו עבור הקורס ונבדקו בחישוב חוזר (`../checks/571-33-trig-identities.py`). לא נמצאו פתרונות רשמיים לשאלונים (ראו מפת הקורס), ולכן הפתרונות לתרגילי הבגרות אינם פתרונות רשמיים.

**הערות ⚠ על התוכנית**

- ⚠ רשימת הזהויות נקראה כאן מתמונת העמוד ולא מהטקסט שחולץ. בתוכנית מודפס "$\sin\alpha\pm\sin\alpha$"; השיעור מניח שהכוונה ל-$\sin\alpha\pm\sin\beta$, כמו בדף הנוסחאות.
- ⚠ זהויות של $\tan(\alpha\pm\beta)$ ושל $\tan2\alpha$ אינן ברשימה שבתוכנית ואינן בדף הנוסחאות. הן לא נלמדות כאן.
- ⚠ התוכנית מתירה הוכחה "באופן אלגברי או גאומטרי" ואינה קובעת איזו. ההוכחה שבסעיף 3, בעזרת סיבוב של מעגל היחידה, היא בחירה של הקורס.
- ⚠ התוכנית אינה מפרטת אילו משוואות הן "משוואות מתאימות". השיעור מסתפק במשוואות שנפתרות בצעד אחד של זהות ואחריו פירוק לגורמים או משוואה ריבועית.
- ⚠ M1: סעיפים ג–ד של שאלה 5 בקיץ תשפ"ד מועד א' עוסקים ביחס בין רדיוסי מעגלים חוסמים. לא ברור אם הנושא נשאר בבחינה, ולכן הם אינם מובאים.
- ⚠ שאלות הבגרות נשענות על שיעורים 30 ו-31 ועל משפט שני המשיקים, שיעור 20 ([`571-20-tangent.md`](571-20-tangent.md)), שאינם ברשימת הידע המקדים של השיעור הזה במפת הקורס. מי שלומד לפי הסדר כבר למד את 30 ו-31.
