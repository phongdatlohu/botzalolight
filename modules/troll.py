from zlapi.models import *
import os
import time
import threading
from zlapi.models import MultiMsgStyle, Mention, MessageStyle
from config import ADMIN

is_reo_running = False

des = {
    'version': "1.0.2",
    'credits': "Nguyễn Đức Tài",
    'description': "Chửi chết cụ 1 con chó được tag"
}

def stop_reo(client, message_object, thread_id, thread_type):
    global is_reo_running
    is_reo_running = False
    client.replyMessage(Message(text="Đã dừng réo tên."), message_object, thread_id, thread_type)

def handle_reo_command(message, message_object, thread_id, thread_type, author_id, client):
    global is_reo_running

    if author_id not in ADMIN:
        client.replyMessage(
            Message(text="Phải là 𝐋𝐈𝐆𝐇𝐓 mới sài đc nha "),
            message_object, thread_id, thread_type
        )
        return

    command_parts = message.split()
    if len(command_parts) < 2:
        client.replyMessage(Message(text="Vui lòng chỉ định lệnh hợp lệ (vd: Troll on hoặc Troll stop)."), message_object, thread_id, thread_type)
        return

    action = command_parts[1].lower()

    if action == "stop":
        if not is_reo_running:
            client.replyMessage(
                Message(text="⚠️ **Tạm Tha Lũ Ngu Bú Cu .**"),
                message_object, thread_id, thread_type
            )
        else:
            stop_reo(client, message_object, thread_id, thread_type)
        return

    if action != "on":
        client.replyMessage(Message(text="Vui lòng chỉ định lệnh 'on' hoặc 'stop'."), message_object, thread_id, thread_type)
        return

    if message_object.mentions:
        tagged_users = message_object.mentions[0]['uid']
    else:
        client.replyMessage(Message(text="Xin Tag 1 Người"), message_object, thread_id, thread_type)
        return

    try:
        with open("trollv2.txt", "r", encoding="utf-8") as file:
            Ngon = file.readlines()
    except FileNotFoundError:
        client.replyMessage(
            Message(text="Không tìm thấy file trollv2.txt."),
            message_object,
            thread_id,
            thread_type
        )
        return

    if not Ngon:
        client.replyMessage(
            Message(text="File trollv2.txt không có nội dung nào để gửi."),
            message_object,
            thread_id,
            thread_type
        )
        return

    is_reo_running = True

    def reo_spam_message_from_file(mentioned_user_id, content_lines, thread_id, thread_type):
        while is_reo_running:
            for line in content_lines:
                if not is_reo_running:
                    break
                # Tạo text mention với ID của người cần tag
                mention_text = f"@{mentioned_user_id}"  # Tên hoặc ID của người cần tag
                # Tính độ dài của phần mention
                mention_length = len(mention_text)
                # Tạo đối tượng Mention, đảm bảo độ dài và vị trí chính xác
                mention = Mention(uid=mentioned_user_id, offset=0, length=mention_length)
                # Tạo nội dung spam với tag và dòng nội dung
                spam_message = Message(text=f"{mention_text} {line.strip()}", mention=mention)
                # Gửi tin nhắn
                client.send(spam_message, thread_id=thread_id, thread_type=thread_type)
                time.sleep(0.30)  # Thêm một khoảng nghỉ giữa các lần gửi tin nhắn

    reo_thread = threading.Thread(target=reo_spam_message_from_file, args=(tagged_users, Ngon, thread_id, thread_type))
    reo_thread.start()

def get_mitaizl():
    return {
        'troll': handle_reo_command
    }