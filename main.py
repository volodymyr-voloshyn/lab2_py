from googletrans import Translator, LANGUAGES

def get_language_info(input_str):
    input_str = input_str.lower()
    
    if input_str in LANGUAGES:
        return LANGUAGES[input_str].title()
    
    for code, full_name in LANGUAGES.items():
        if full_name.lower() == input_str:
            return code
            
    return "Помилка: мову не знайдено"

def identify_source_language(text_sample):
    service = Translator()
    detection = service.detect(text_sample)
    # Повертаємо форматований рядок із кодом та коефіцієнтом впевненості
    return f"Визначена мова: {detection.lang} (точність: {detection.confidence:.2f})"

def perform_translation(input_text, target):
    service = Translator()
    try:
        # Автоматичне визначення цільового коду:
        # Якщо введено довге слово, шукаємо його код через допоміжну функцію
        language_code = get_language_info(target) if len(target) > 2 else target
        
        translation = service.translate(input_text, dest=language_code)
        return translation.text
    except Exception as error:
        return f"Сталася помилка при перекладі: {error}"

if __name__ == "__main__":
    original_text = "Привіт, давай зустрінемося? Як справи?"
    requested_lang = "English"
    
    print(f"Оригінал: {original_text}")
    print(identify_source_language(original_text))
    
    # Виводимо інформацію про мову призначення
    lang_status = get_language_info(requested_lang)
    print(f"Цільовий параметр: {lang_status}")
    
    # Фінальний результат
    translated_result = perform_translation(original_text, requested_lang)
    print(f"Результат перекладу: {translated_result}")
    