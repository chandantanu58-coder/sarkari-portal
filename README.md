# Sarkari Portal – roz apne aap update (GitHub Pages)

Ye project roz subah 6:00 baje (IST) sarkariresult.com se Latest Job, Admit Card, Outsourcing aur Govt Services lekar
aapka page khud update karta hai. Aapko kuch karna nahi padta, ye bilkul free hai.

## Ek baar ka setup (10 minute)
1. github.com par free account banayein, phir **New repository** banayein (naam: `sarkari-portal`, **Public** rakhein).
2. Is zip ki saari files upload karein (`build.py`, `template.html`, `README.md` aur `.github` folder).
   Dhyan rahe: `.github/workflows/update.yml` apne folder ke saath hi upload ho.
3. Repository mein **Settings → Pages → Source** mein **GitHub Actions** chunein.
4. **Actions** tab kholein → "Daily update" → **Run workflow** dabayein.
5. 1-2 minute baad aapka page `https://<aapka-username>.github.io/sarkari-portal/` par live hoga.

Uske baad ye roz subah apne aap chalega. Kabhi turant refresh chahiye to Actions mein "Run workflow" dabayein.

## Zaroori baatein
- Agar sarkariresult.com apna layout badle ya bot ko rok de, build "fail" ho jata hai aur **purana page jaisa tha waisa hi rehta hai**
  (galat ya khaali data publish nahi hota). Actions tab mein red cross dikhega. Tab Claude se bolein: "build.py theek karo".
- 10th/12th/Graduation category naam ke keywords se apne aap lagti hai, isliye kabhi galat ho sakti hai.
  Keywords `build.py` mein `T12`, `TG`, `T10` lists mein hain.
- Local test: `pip install beautifulsoup4` phir `python build.py` chalayein; output `out/index.html` mein banega.
