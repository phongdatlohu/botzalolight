import os
import importlib
import random
from zlapi.models import Message

des = {
    'version': "1.0.2",
    'credits': "Dang Quang Huy",
    'description': "Xem toàn bộ lệnh hiện có của bot"
}

# Danh sách các emoji
emojis = ['User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User', 'User']

def get_all_mitaizl():
    mitaizl = {}

    for module_name in os.listdir('modules'):
        if module_name.endswith('.py') and module_name != '__init__.py':
            module_path = f'modules.{module_name[:-3]}'
            module = importlib.import_module(module_path)

            if hasattr(module, 'get_mitaizl'):
                module_mitaizl = module.get_mitaizl()
                mitaizl.update(module_mitaizl)

    command_names = list(mitaizl.keys())
    
    return command_names

def handle_menu_command(message, message_object, thread_id, thread_type, author_id, client):
    command_names = get_all_mitaizl()
    total_mitaizl = len(command_names)
    
    # Thêm emoji ngẫu nhiên vào trước mỗi lệnh
    numbered_mitaizl =  [f". {random.choice(emojis)} {name}" for i, name in enumerate(command_names)]
    menu_message = f" ──⭔/-li 𝐏𝐚𝐧𝐞𝐥 𝐓𝐨𝐨𝐥𝐬 𝐁𝐲 𝐋𝐢𝐠𝐡𝐭 🛸 /-li  \n{total_mitaizl}                   /-li 𝐋𝐢𝐠𝐡𝐭 𝐕𝐚 𝐂𝐡𝐮𝐨𝐢 𝐍𝐠𝐚𝐲 𝐋𝐚𝐦 𝐂𝐡𝐮 𝐒𝐚𝐧 𝐖𝐚𝐫 /-li \n-------------𝑼𝒑𝒅𝒂𝒕𝒆 💮 : 𝟏.𝟎𝟑 /-li \n" + "\n".join(numbered_mitaizl)

    message_to_send = Message(text=menu_message)

    client.replyMessage(message_to_send, message_object, thread_id, thread_type)

def get_mitaizl():
    return {
        'menu1': handle_menu_command
    }