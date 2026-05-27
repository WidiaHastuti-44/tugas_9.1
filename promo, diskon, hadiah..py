spam_kata = {"promo", "diskon", "hadiah"}

email = "Dapatkan hadiah dan diskon besar hari ini"

email_kata = set(email.lower().split())

# intersection adalah untuk mengecek antara dua atau lebih dari satu kata
#lower untuk mengubah menjadi huruf kecil
#split adalah buat memecah kata2nya

if spam_kata.intersection(email_kata):
    print("Email kemungkinan SPAM")
else:
    print("Email aman")
