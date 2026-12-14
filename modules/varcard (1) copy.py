import os
import time
import threading
from zlapi.models import *
from config import ADMIN

is_reo_running = False

des = {
    'version': "1.0.2",
    'credits': "Dzi X Mode",
    'description': "Gửi danh thiếp với nội dung từ tệp txt đã được chỉ định + tag người dùng"
}

def stop_reo(client, message_object, thread_id, thread_type):
    global is_reo_running
    is_reo_running = False
    client.replyMessage(Message(text="Đã dừng gửi danh thiếp."), message_object, thread_id, thread_type, ttl=60000)

def handle_cardinfo_command(message, message_object, thread_id, thread_type, author_id, client):
    global is_reo_running

    if author_id not in ADMIN:
        client.replyMessage(
            Message(text="Quyền lồn biẻn giới"),
            message_object, thread_id, thread_type, ttl=60000
        )
        return

    command_parts = message.split()
    if len(command_parts) < 2:
        client.replyMessage(Message(text="Vui lòng chỉ định lệnh hợp lệ (vd: cardavt on hoặc cardavt stop)."), message_object, thread_id, thread_type, ttl=60000)
        return

    action = command_parts[1].lower()

    if action == "stop":
        if not is_reo_running:
            client.replyMessage(
                Message(text="⚠️ **Đã dừng gửi danh thiếp.**"),
                message_object, thread_id, thread_type, ttl=60000
            )
        else:
            stop_reo(client, message_object, thread_id, thread_type)
        return

    if action != "on":
        client.replyMessage(Message(text="Vui lòng chỉ định lệnh 'on' hoặc 'stop'."), message_object, thread_id, thread_type, ttl=60000)
        return

    if message_object.mentions:
        tagged_user = message_object.mentions[0]['uid']
    else:
        client.replyMessage(
            Message(text="Vui lòng tag người dùng cần gửi danh thiếp."),
            message_object,
            thread_id,
            thread_type, ttl=6000
        )
        return

    try:
        with open("noidung.txt", "r", encoding="utf-8") as file:
            contents = file.readlines()
    except FileNotFoundError:
        client.replyMessage(
            Message(text="Không tìm thấy file noidung.txt."),
            message_object,
            thread_id,
            thread_type,
            ttl=5000
        )
        return

    if not contents:
        client.replyMessage(
            Message(text="File noidung.txt không có nội dung nào để gửi."),
            message_object,
            thread_id,
            thread_type,
            ttl=6000
        )
        return

    is_reo_running = True

    def card_loop():
        for content in contents:
            if not is_reo_running:
                break
            # Lấy thông tin người dùng từ API
            user_info = client.fetchUserInfo(tagged_user).changed_profiles.get(tagged_user)
            avatarUrl = user_info.avatar if user_info else None

            if not avatarUrl:
                client.replyMessage(
                    Message(text="Không tìm thấy ảnh đại diện của người dùng."),
                    message_object,
                    thread_id,
                    thread_type
                )
                continue

            # Chèn nội dung vào phần "phone" của danh thiếp
            try:
                client.sendBusinessCard(
                    userId=tagged_user,
                    phone=content.strip(),  # Chèn nội dung vào phần "phone"
                    qrCodeUrl=avatarUrl,  # Chèn ảnh đại diện vào phần "qrcode"
                    thread_id=thread_id,
                    thread_type=thread_type, ttl=6000
                )
                time.sleep(0)  # Đảm bảo không bị quá tải tin nhắn
            except Exception as e:
                print(f"Lỗi khi gửi danh thiếp: {e}")
                client.send(
                    Message(text="Đã xảy ra lỗi khi gửi danh thiếp. Vui lòng thử lại sau."),
                    thread_id=thread_id,
                    thread_type=thread_type
                )

    card_thread = threading.Thread(target=card_loop)
    card_thread.start()

def get_mitaizl():
    return {
        'cardvar': handle_cardinfo_command  # Lệnh cardavt cho gửi danh thiếp
    }

