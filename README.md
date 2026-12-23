# 🛡️ PhishGuard: AI Based Phishing Message Detection

Mobile users ke liye SMS / WhatsApp / email phishing checker (English + Hinglish).

## Run
    pip install -r requirements.txt
    streamlit run app.py
Phone par: laptop aur phone same Wi-Fi par rakhein aur terminal ka "Network URL" kholein.

## Real dataset aur accuracy
1. https://data.mendeley.com/datasets/f45bkkt8pr/1 se dataset download karein (Mishra & Soni, 2022).
2. CSV ko is folder mein `sms.csv` naam se rakhein.
3. `python evaluate.py` chalayein. Jo numbers aayein wahi presentation mein likhein.

## Kaise kaam karta hai
1. **TF-IDF** message ke words aur character patterns ko numbers banata hai.
2. **Logistic Regression** phishing ki probability nikalta hai (60% weight).
3. **Rules** link, OTP request, urgency, lottery jaise signals pakadte hain (40% weight). Strong rules hon to score kam se kam 70.
4. Score: 60+ Phishing, 35-59 Suspicious, baaki Safe lagta hai. Reasons bhi dikhte hain.

Flow: Message -> TF-IDF + Rules -> Risk score -> Verdict + reasons

## Limitations
- data.csv sirf 40 haath se likhe sample messages ka demo data hai, isliye accuracy claim nahi karte.
- Naye tarah ke scam miss ho sakte hain.

## Future scope
Bada real dataset, Android app (automatic SMS scan), aur regional languages.

## GitHub par upload
1. github.com -> New repository -> naam `PhishGuard` -> Public.
2. "uploading an existing file" -> saari files drag karein -> Commit.

## Presentation (6 slides)
1. Problem: fake SMS/WhatsApp se fraud
2. Solution: PhishGuard
3. Flow diagram (upar wala)
4. Tech: Python, scikit-learn, Streamlit
5. Live demo: ek scam aur ek safe message
6. Limitations aur future scope

## Judges ke sawal
- **AI kahan hai?** ML model data se patterns seekhta hai; rules explanation dete hain.
- **Privacy?** App message save nahi karta.
- **Accuracy?** Demo data chhota hai; bade labelled dataset par train/test split se naapenge.
