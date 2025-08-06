import random

responses = {
    "hai": ["Halo!", "Hai juga!", "Selamat datang! Ada yang bisa saya bantu?"],
    "apa kabar": ["Saya baik, terima kasih!", "Luar biasa! Anda sendiri?", "Siap membantu!"],
    "siapa kamu": ["Saya adalah chatbot AI sederhana buatan Fath."],
    "terima kasih": ["Sama-sama!", "Senang membantu!", "Kapan saja!"],
    "selamat tinggal": ["Sampai jumpa!", "Semoga harimu menyenangkan!", "Dadah!"],
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "Maaf, saya belum mengerti itu. Bisa dijelaskan lagi?"

def main():
    print("Chatbot: Halo! Saya adalah chatbot sederhana. Ketik 'selamat tinggal' untuk keluar.")
    while True:
        user_input = input("Kamu: ")
        if "selamat tinggal" in user_input.lower():
            print("Chatbot: Sampai jumpa!")
            break
        response = get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    main()
