from flask import Flask
from flask_socketio import SocketIO, emit
import threading
import queue

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# Command queue for passing UI commands to the Brain
command_queue = queue.Queue()

# Global state to share between Delila's brain and the UI
delila_state = {
    "status": "Sleeping",
    "thought": "Awaiting wake word...",
    "colony_size": 1,
    "last_command": "",
    "last_response": ""
}

@socketio.on('connect')
def handle_connect():
    print("👑 King has connected to the Dashboard.")
    emit('status_update', delila_state)

@socketio.on('manual_command')
def handle_command(data):
    cmd = data.get('command')
    if cmd:
        print(f"📥 Received Manual Command: {cmd}")
        command_queue.put(cmd)

def update_state(new_state):
    global delila_state
    delila_state.update(new_state)
    socketio.emit('status_update', delila_state)

def get_manual_command():
    try:
        return command_queue.get_nowait()
    except queue.Empty:
        return None

def run_server():
    print("📡 Starting Royal Status Server on port 5000...")
    socketio.run(app, host='0.0.0.0', port=5000, debug=False, use_reloader=False)

def start_server_thread():
    thread = threading.Thread(target=run_server, daemon=True)
    thread.start()
    return thread
