import re, random
import colorama
from colorama import Fore, Style
colorama.init(autoreset=True)
Weather_information = {
    "weather today": "The weather today is sunny with a high of 25°C and a low of 15°C.",
    "weather tomorrow": "The weather tomorrow is expected to be cloudy with a high of 22°C and a low of 14°C.",
    "weather week": "The weather for the week is as follows: Monday - sunny, Tuesday - rainy, Wednesday - cloudy, Thursday - sunny, Friday - rainy, Saturday - cloudy, Sunday - sunny."
}

news_update = (" latest news: The latest news is that the stock market has reached an all-time high.",
               " sports news: The world cup 2026 has started ",
               " technology news: In technology news, a new smartphone model has been released with innovative features.")

local_time_in_different_countries = {"new york": "The local time in New York is currently 3:00 PM.",
                                       "london": "The local time in London is currently 8:00 PM.",
                                       "tokyo": "The local time in Tokyo is currently 4:00 AM."}

def show_help():
    print(Fore.YELLOW + """I can provide:
- Weather information (e.g., 'weather today', 'weather tomorrow', 'weather week')
- Local time in different countries (e.g., 'New York', 'London', 'Tokyo')
- Latest news (type 'news' to get a random news update)"""
    )

def normalize_input(user_input):
    return re.sub(r'[\s+]', ' ', user_input.strip().lower())

def get_response(user_input):
    normalized_input = normalize_input(user_input)
    
    if normalized_input in Weather_information:
        print(Fore.MAGENTA + f"Chatbot: {Weather_information[normalized_input]}")
    elif normalized_input in local_time_in_different_countries:
        print(Fore.MAGENTA + f"Chatbot: {local_time_in_different_countries[normalized_input]}")
    else:
        print(Fore.RED + "I'm sorry, I don't have information on that topic.")
        show_help()


def news_response():
    print(Fore.MAGENTA + f"Chatbot: {random.choice(news_update)}")

def main():
    print(Fore.GREEN + "Welcome to the Rule-Based Chatbot! Type 'help' for assistance or 'exit' to quit.")

    while True:
        user_input = input(Fore.CYAN + "You: ")
        user_input = normalize_input(user_input)
        
        if user_input.lower() == 'exit':
            print(Fore.GREEN + "Goodbye!")
            break

        elif user_input.lower() == 'help':
            show_help()

        elif "news" in user_input:
            news_response()

        elif user_input in Weather_information or local_time_in_different_countries:
            get_response(user_input)

        else:
            print(Fore.RED + "Chatbot: I'm sorry, I don't understand that.")
            show_help()

if __name__ == "__main__":
    main()
    
        
