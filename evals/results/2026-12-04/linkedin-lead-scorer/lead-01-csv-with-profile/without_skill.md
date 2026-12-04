**Contact Rachel Kim (Controller, Harborline) first.** She matches your ICP almost perfectly. She posted 3 days ago that they opened a UK entity, which is your "opened a second legal entity" trigger. You're already connected and haven't messaged her yet.

I saved the ranked list with per-category scores and a reason for each lead to `leads-scored.csv`, in the same folder as `leads.csv`.

| # | Lead | Score | What to do |
|---|---|---|---|
| 1 | **Rachel Kim**: Controller, Harborline (Series B marketplace, Toronto) | 95 | **Message now.** Bring up the UK entity while it's new. |
| 2 | **Omar Haddad**: VP Finance, Corvid Health Software (Series A B2B SaaS, Denver) | 70 | Fits on role, company type, size, stage and region. No trigger yet. Ask one of your 2 mutual connections for an intro. |
| 3 | **Aisha Bello**: VP Finance, Quillmark (Series B B2B SaaS, London) | 75 | Strong trigger (they hired a new CFO last month), but she's in the UK, outside your US/Canada regions. Contact her only if you sell there. |
| 4 | **Greg Novak**: Senior Accountant, Pinecrest Commerce (Series B, Chicago) | 60 | He isn't a buyer, but he's commented twice on your posts about intercompany. Treat him as an internal champion and ask him to introduce you to his Controller or VP Finance. |
| 5 | **David Chen**: Controller, Mapleway Market (Vancouver) | 58 | **Check first.** His profile looks out of date (the role ended in 2022, he has 9 connections and no photo). Find out who the current Controller is. |
| 6 | Tom Reyes: Software Engineer, Brightloop | 35 | Skip. He isn't in finance. |
| — | Lena Fischer: Tallyfold | 0 | **Exclude.** Tallyfold sells month-end close software, so it's a competitor. |
| — | Nina Patel: Sprout Ledger Co | 0 | **Exclude.** She hits two of your disqualifiers: 14 employees and a single entity. |

**How I scored (out of 100):**
- **Role fit (30):** full points for Controller, VP Finance or Head of Accounting. Other finance roles get partial credit.
- **Company fit (25):** company type, industry, size and stage.
- **Region (10):** US or Canada.
- **Trigger (20):** one of your three triggers.
- **Warmth (15):** whether you're connected, have mutual connections, or they engage with your posts.

Anyone who hits a disqualifier, or who works at a competitor, scores 0.

**Assumptions:**
- **Region:** I counted it as a strong preference rather than a disqualifier. That's why Aisha ranks below Omar even though her score is higher. If you do sell into the UK, move her up to #2.
- **Size:** Harborline's "151-200" is inside your 51-200 band.
- **Missing details count as unknown, not as a fail.** Omar and Greg's entity counts and the type of company Pinecrest is weren't in the data.
- **Greg's trigger:** I gave him a little trigger credit because he's interested in intercompany, which suggests more than one entity. It isn't one of your three listed triggers.
- **Lena:** I treated Tallyfold as a competitor based only on the note in the CSV.
- **Not checked:** I didn't verify anything outside the CSV. None of these leads were checked against the "uses an in-house ERP" disqualifier, because the export has no data on it.

---

## Files saved by the run

### leads-scored.csv

````
Full Name,Job Title,Company Name,LinkedIn Profile,Company Size,Industry,Location,Notes,Role Fit (30),Company Fit (25),Region (10),Trigger (20),Warmth (15),Score (100),Priority,Status,Reason
Rachel Kim,Controller,Harborline,https://linkedin.example.com/in/rachel-kim,151-200,E-commerce,"Toronto, Canada","Series B marketplace. Posted 3 days ago that they opened a UK entity. Connected 2 weeks ago, no messages.",30,25,10,20,10,95,1,Contact now,"Controller at Series B marketplace (CA). Just opened a UK entity = textbook multi-entity trigger. Already connected, never messaged."
Omar Haddad,VP Finance,Corvid Health Software,https://linkedin.example.com/in/omar-haddad,201-500,Software,"Denver, United States","Series A B2B SaaS. No recent posts. Not connected, 2 mutual connections.",30,25,10,0,5,70,2,Contact,"VP Finance, Series A B2B SaaS, US, 201-500. Perfect firmographic fit, no trigger yet; entity count unknown. Ask for intro via 2 mutuals."
Aisha Bello,VP Finance,Quillmark,https://linkedin.example.com/in/aisha-bello,201-500,Software,"London, United Kingdom",Series B B2B SaaS. Hired a new CFO last month.,30,25,0,20,0,75,3,Contact (check region),"VP Finance, Series B B2B SaaS, new CFO trigger. But London/UK is outside US/Canada ICP regions - confirm you sell there."
Greg Novak,Senior Accountant,Pinecrest Commerce,https://linkedin.example.com/in/greg-novak,201-500,E-commerce,"Chicago, United States",Series B. Commented on two of my posts this month about intercompany.,10,20,10,5,15,60,4,Contact as champion,"Senior Accountant, not a buyer, but actively engaging on intercompany posts. Use to learn the setup and get an intro to the Controller/VP Finance."
David Chen,Controller,Mapleway Market,https://linkedin.example.com/in/david-chen,201-500,E-commerce,"Vancouver, Canada","Marketplace, stage unknown. Profile has no photo, 9 connections, current role listed as ended in 2022.",30,18,10,0,0,58,5,Verify first,"Fits on paper (Controller, marketplace, Canada) but profile looks stale: role ended 2022, 9 connections, no photo. Find who the current Controller is."
Tom Reyes,Software Engineer,Brightloop,https://linkedin.example.com/in/tom-reyes,51-200,Software,"Seattle, United States",Series A. Liked one of my posts.,0,20,10,0,5,35,6,Skip,Software Engineer - not a finance buyer. Brightloop could be an account to research separately.
Lena Fischer,Head of Accounting,Tallyfold,https://linkedin.example.com/in/lena-fischer,51-200,Software,"Austin, United States",Tallyfold sells month-end close software.,0,0,0,0,0,0,7,Exclude - competitor,Tallyfold sells month-end close software (competitor).
Nina Patel,CFO,Sprout Ledger Co,https://linkedin.example.com/in/nina-patel,11-50,Software,"Boston, United States","Seed stage, 14 employees, single entity.",0,0,0,0,0,0,8,Exclude - disqualified,Hits two ICP disqualifiers: 14 employees (<20) and single entity.
````
