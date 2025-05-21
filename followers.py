import os
import datetime
import requests
from getpass import getpass
import telebot
from concurrent.futures import ThreadPoolExecutor
import time
import urllib3
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Disable insecure request warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TOKEN = '7988431036:AAEBEZ8x17NpXobXJ7nVmifhUuTE1ThNskY'
bot = telebot.TeleBot(TOKEN)

# Configure retry strategy for requests
retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[408, 429, 500, 502, 503, 504]
)
adapter = HTTPAdapter(max_retries=retry_strategy)
http = requests.Session()
http.mount("https://", adapter)
http.mount("http://", adapter)

def send_follow(username, password, coo1, coo2, target):
    try:
        cookies = {
            '_ga': 'GA1.2.379003127.1700346804',
            '_gid': 'GA1.2.2030621174.1700346804',
            coo1: coo2,
        }
        
        headers = {
            'authority': 'instamoda.org',
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'ar-AE,ar;q=0.9,en-US;q=0.8,en;q=0.7',
            'referer': 'https://instamoda.org/tools',
            'sec-ch-ua': '"Chromium";v="111", "Not(A:Brand";v="8"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Linux; Android 12; SM-M317F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Mobile Safari/537.36',
        }
        
        response = http.get('https://instamoda.org/tools/send-follower', cookies=cookies, headers=headers, timeout=30)
        
        for cookie_name, cookie_value in response.cookies.items():
            pass
        
        cookies = {
            '_ga': 'GA1.2.379003127.1700346804',
            '_gid': 'GA1.2.2030621174.1700346804',
            cookie_name: cookie_value,
        }
        
        headers = {
            'authority': 'instamoda.org',
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'ar-AE,ar;q=0.9,en-US;q=0.8,en;q=0.7',
            'cache-control': 'max-age=0',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://instamoda.org',
            'referer': 'https://instamoda.org/tools/send-follower',
            'sec-ch-ua': '"Chromium";v="111", "Not(A:Brand";v="8"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Linux; Android 12; SM-M317F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Mobile Safari/537.36',
        }
        
        params = {
            'formType': 'findUserID',
        }
        
        data = {
            'username': target,
        }
        
        response = http.post('https://instamoda.org/tools/send-follower', params=params, cookies=cookies, headers=headers, data=data, timeout=30)
        id = response.text.split('<input type="hidden" name="userID" value="')[1].split('"')[0]
        
        cookies = {
            '_ga': 'GA1.2.379003127.1700346804',
            '_gid': 'GA1.2.2030621174.1700346804',
            cookie_name: cookie_value,
        }
        
        headers = {
            'authority': 'instamoda.org',
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'ar-AE,ar;q=0.9,en-US;q=0.8,en;q=0.7',
            'cache-control': 'max-age=0',
            'referer': 'https://instamoda.org/tools/send-follower',
            'sec-ch-ua': '"Chromium";v="111", "Not(A:Brand";v="8"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Linux; Android 12; SM-M317F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Mobile Safari/537.36',
        }
        
        response = http.get(f'https://instamoda.org/tools/send-follower/{id}', cookies=cookies, headers=headers, timeout=30)
        
        cookies = {
            '_ga': 'GA1.2.379003127.1700346804',
            '_gid': 'GA1.2.2030621174.1700346804',
            cookie_name: cookie_value,
        }
        
        headers = {
            'authority': 'instamoda.org',
            'accept': 'application/json, text/javascript, */*; q=0.01',
            'accept-language': 'ar-AE,ar;q=0.9,en-US;q=0.8,en;q=0.7',
            'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'origin': 'https://instamoda.org',
            'referer': f'https://instamoda.org/tools/send-follower/{id}',
            'sec-ch-ua': '"Chromium";v="111", "Not(A:Brand";v="8"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Linux; Android 12; SM-M317F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Mobile Safari/537.36',
            'x-requested-with': 'XMLHttpRequest',
        }
        
        params = {
            'formType': 'send',
        }
        
        data = {
            'adet': '300',
            'userID': id,
            'userName': target,
        }
        
        response = http.post(
            f'https://instamoda.org/tools/send-follower/{id}',
            params=params,
            cookies=cookies,
            headers=headers,
            data=data,
            timeout=30
        )
        
        if response.json()['status'] == 'success':
            print(f'Successfully sent followers to @{target}')
    
    except Exception as e:
        print(f"Error in send_follow: {str(e)}")

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Welcome to the Instagram follower bot ❤️\n\n📢 Our channel: [@j4tnx1]\n📩 Contact: [@j4tnx]")
    bot.send_message(message.chat.id, "Send me the fake account username.")
    bot.register_next_step_handler(message, get_username)

def get_username(message):
    username = message.text
    bot.send_message(message.chat.id, f"Username: {username}. Now send me the password.")
    bot.register_next_step_handler(message, get_password, username)

def get_password(message, username):
    password = message.text
    bot.send_message(message.chat.id, "Please wait while we log in...")
    bot.send_message(message.chat.id, "Now send me the target username you want to send followers to.")
    bot.register_next_step_handler(message, get_target, username, password)

def get_target(message, username, password):
    target = message.text
    bot.send_message(message.chat.id, f"Checking the fake account and target username: {target}...")
    
    headers = {
        'authority': 'instamoda.org',
        'accept': 'application/json, text/javascript, */*; q=0.01',
        'accept-language': 'ar-AE,ar;q=0.9,en-US;q=0.8,en;q=0.7',
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'origin': 'https://instamoda.org',
        'referer': 'https://instamoda.org/login',
        'sec-ch-ua': '"Chromium";v="111", "Not(A:Brand";v="8"',
        'sec-ch-ua-mobile': '?1',
        'sec-ch-ua-platform': '"Android"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Linux; Android 12; SM-M317F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Mobile Safari/537.36',
        'x-requested-with': 'XMLHttpRequest',
    }
    
    params = ''
    data = {
        'username': username,
        'password': password,
        'userid': '',
        'antiForgeryToken': '92e040589f9f0237f5ddd02297bbcf92',
    }
    
    try:
        response = http.post('https://instamoda.org/login', params=params, headers=headers, data=data, timeout=30)
        
        if response.json()['status'] == 'success':
            for cookie_name, cookie_value in response.cookies.items():
                pass
            with ThreadPoolExecutor() as executor:
                executor.submit(send_follow, username, password, cookie_name, cookie_value, target)
            bot.send_message(message.chat.id, f"Followers sent successfully!")
        else:
            bot.send_message(message.chat.id, "Login failed. Please check the fake account username and password.")
    
    except Exception as e:
        bot.send_message(message.chat.id, f"An error occurred: {str(e)}")

# Add retry logic for the bot polling
while True:
    try:
        bot.polling(none_stop=True, timeout=30)
    except Exception as e:
        print(f"Bot polling error: {str(e)}")
        time.sleep(5)
        continue