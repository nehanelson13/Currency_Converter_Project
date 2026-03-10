from flask import Flask, render_template, request
import requests

app = Flask(__name__)

history = []

currencies = {

"USD":"US Dollar",
"EUR":"Euro",
"GBP":"British Pound",
"INR":"Indian Rupee",
"JPY":"Japanese Yen",
"AUD":"Australian Dollar",
"CAD":"Canadian Dollar",
"CNY":"Chinese Yuan",
"CHF":"Swiss Franc",
"SGD":"Singapore Dollar",
"AED":"UAE Dirham",
"NZD":"New Zealand Dollar",
"KRW":"South Korean Won",
"THB":"Thai Baht",
"ZAR":"South African Rand",
"MYR":"Malaysian Ringgit",
"IDR":"Indonesian Rupiah",
"PHP":"Philippine Peso",
"SAR":"Saudi Riyal",
"QAR":"Qatari Riyal",
"KWD":"Kuwaiti Dinar",
"BHD":"Bahraini Dinar",
"OMR":"Omani Rial",
"PKR":"Pakistani Rupee",
"LKR":"Sri Lankan Rupee",
"NPR":"Nepalese Rupee",
"BDT":"Bangladeshi Taka",
"TRY":"Turkish Lira",
"RUB":"Russian Ruble",
"BRL":"Brazilian Real",
"MXN":"Mexican Peso",
"ARS":"Argentine Peso",
"CLP":"Chilean Peso",
"COP":"Colombian Peso",
"PEN":"Peruvian Sol",
"SEK":"Swedish Krona",
"NOK":"Norwegian Krone",
"DKK":"Danish Krone",
"PLN":"Polish Zloty",
"CZK":"Czech Koruna",
"HUF":"Hungarian Forint",
"RON":"Romanian Leu",
"BGN":"Bulgarian Lev",
"HRK":"Croatian Kuna",
"ILS":"Israeli Shekel",
"EGP":"Egyptian Pound",
"MAD":"Moroccan Dirham",
"NGN":"Nigerian Naira",
"GHS":"Ghanaian Cedi",
"KES":"Kenyan Shilling"

}

@app.route("/", methods=["GET","POST"])
def index():

    result = None
    rate = None

    if request.method == "POST":

        from_currency = request.form["from_currency"]
        to_currency = request.form["to_currency"]
        amount = float(request.form["amount"])

        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"

        response = requests.get(url)
        data = response.json()

        rate = data["rates"][to_currency]
        result = round(amount * rate,2)

        history.append({
            "from":from_currency,
            "to":to_currency,
            "amount":amount,
            "result":result
        })

    return render_template(
        "index.html",
        currencies=currencies,
        result=result,
        rate=rate,
        history=history
    )

if __name__ == "__main__":
    app.run(debug=True)