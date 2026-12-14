from zlapi.models import Message
import requests

des = {
    'version': "1.0.2",
    'credits': "時崎狂三 ",
    'description': "thông tin admin"
}

def handle_ad_command(message, message_object, thread_id, thread_type, author_id, client):
    uptime_message = "🐯𝐋𝐢𝐠𝐡𝐭 𝐓𝐨𝐨𝐥𝐬 🛸  \n💸Ngày Sinh: 13/04/2009\n🙎Không Có người yêu\n⚜️嘉明和志靜嘉明学校嘉明和志靜嘉明学校 \n 💦👉🤪"
    message_to_send = Message(text=uptime_message)
    
    api_url = 'https://duongkum999.tech/gai/'
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
        }

        response = requests.get(api_url, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        video_url = data.get('data', '')
        thumbnail_url = 'https://i.imgur.com/S3V0lvV.jpeg'
        duration = '100'

        client.sendRemoteVideo(
            video_url, 
            thumbnail_url,
            duration=duration,
            message=message_to_send,
            thread_id=thread_id,
            thread_type=thread_type,
            width=1080,
            height=1920
        )
        
    except requests.exceptions.RequestException as e:
        error_message = Message(text=f"Đã xảy ra lỗi khi gọi API: {str(e)}")
        client.sendMessage(error_message, thread_id, thread_type)
    except Exception as e:
        error_message = Message(text=f"Đã xảy ra lỗi: {str(e)}")
        client.sendMessage(error_message, thread_id, thread_type)

def get_mitaizl():
    return {
        'admin': handle_ad_command
    }