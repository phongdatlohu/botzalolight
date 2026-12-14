import time
import random
import requests
from zlapi.models import Message, ThreadType
from datetime import datetime, timedelta
import pytz
import threading

time_messages = {
    "05:00": "🎉𝐀𝐝𝐦𝐢𝐧 : 𝐋𝐢𝐠𝐡𝐭 Chào Buổi Sang Chúc Bạn Ngày Mới Thật Nhiều Năng Lượng .",
    "06:00": "6h sáng rồi ! một ngày vui vẻ nhé.",
    "07:30": "Đi học thôi nào :3",
    "09:00": "Chúc bạn một buổi sáng hiệu quả! Đừng quên nghỉ ngơi.",
    "09:30": "Chỉ còn một giờ nữa là đến giờ nghỉ trưa. Hãy chuẩn bị nhé!",
    "10:30": "Giờ nghỉ trưa! Thời gian để nạp năng lượng.",
    "11:00": "Chúc bạn buổi trưa làm việc hiệu quả.",
    "12:00": "12 giờ rồi nghỉ ngơi thôi !",
    "14:00": "chúc bạn vui vẻ nhó 🥰",
    "15:00": "Một buổi chiều vui vẻ! Đừng quên đứng dậy và vận động.",
    "17:00": "Kết thúc một ngày làm việc! Hãy thư giãn.",
    "18:00": "Chào buổi tối! Thời gian để thư giãn sau một ngày dài.",
    "19:00": "Thời gian cho bữa tối! Hãy thưởng thức bữa ăn ngon miệng.",
    "21:00": "Một buổi tối tuyệt vời! Hãy tận hưởng thời gian bên gia đình.",
    "22:00": "Sắp đến giờ đi ngủ! Hãy chuẩn bị cho một giấc ngủ ngon.",
    "23:00": "Cất điện thoại đi ngủ thôi nào thức đêm không tốt đâu!",
    "00:00": "Light 🐳🐽 chúc các cạu ngủ ngon nhó"
}

vn_tz = pytz.timezone('Asia/Ho_Chi_Minh')

def start_auto(client):
    try:
        listvd = "https://raw.githubusercontent.com/nguyenductai206/list/refs/heads/main/listvideo.json"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
        }
        
        response = requests.get(listvd, headers=headers)
        response.raise_for_status()
        urls = response.json()
        video_url = random.choice(urls)

        thumbnail_url = "https://i.imgur.com/wudT3ID.jpeg"
        duration = '1000'

    except Exception as e:
        print(f"Error fetching video list: {e}")
        return

    all_group = client.fetchAllGroups()
    allowed_thread_ids = [gid for gid in all_group.gridVerMap.keys() if gid != '9034032228046851908']

    last_sent_time = None

    while True:
        now = datetime.now(vn_tz)
        current_time_str = now.strftime("%H:%M")
        
        if current_time_str in time_messages and (last_sent_time is None or now - last_sent_time >= timedelta(minutes=1)):
            message = time_messages[current_time_str]
            for thread_id in allowed_thread_ids:
                gui = Message(text=f"[𝐋𝐢𝐠𝐡𝐭 𝐌𝐨𝐝𝐞 🐽 AUTOSEND {current_time_str} ]\n> {message}")
                try:
                    client.sendRemoteVideo(
                        video_url, 
                        thumbnail_url,
                        duration=duration,
                        message=gui,
                        thread_id=thread_id,
                        thread_type=ThreadType.GROUP,
                        width=1080,
                        height=1920
                    )
                    time.sleep(0.3)
                except Exception as e:
                    print(f"Error sending message to {thread_id}: {e}")
            last_sent_time = now
        
        time.sleep(30)

def handle_autosend_start(message, message_object, thread_id, thread_type, author_id, client):
    # Khởi chạy auto trong luồng riêng
    threading.Thread(target=start_auto, args=(client,), daemon=True).start()
    response_message = Message(text="AutoSend Đã Bắt Đầu Chạy ✅🚀")
    client.replyMessage(response_message, message_object, thread_id, thread_type)

def get_mitaizl():
    return {
        'autosend_on': handle_autosend_start
    }