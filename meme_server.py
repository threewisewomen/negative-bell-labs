#!/usr/bin/env python3
from flask import Flask
import subprocess
import os

app = Flask(__name__)

# Path to sound files
SOUND_DIR = "/storage/emulated/0/MemeServer/MemeSounds"

@app.route('/play/<sound_name>')
def play_sound(sound_name):
    """Play sound file via ffplay"""
    sound_file = f"{SOUND_DIR}/{sound_name}.mp3"
    
    if not os.path.exists(sound_file):
        return f"Sound not found: {sound_name}", 404
    
    try:
        # ffplay with no display, auto-exit, quiet mode
        subprocess.Popen(['ffplay', '-nodisp', '-autoexit', '-loglevel', 'quiet', sound_file])
        return f"Playing: {sound_name}", 200
    except Exception as e:
        return f"Error: {str(e)}", 500

@app.route('/status')
def status():
    """Check server status"""
    sounds = os.listdir(SOUND_DIR)
    return f"Meme Server Active. Available sounds: {len(sounds)}", 200

@app.route('/list')
def list_sounds():
    """List available sounds"""
    sounds = [f.replace('.mp3', '') for f in os.listdir(SOUND_DIR) if f.endswith('.mp3')]
    return {"sounds": sounds}, 200

if __name__ == '__main__':
    print("Starting Meme Server on port 8080...")
    print(f"Sound directory: {SOUND_DIR}")
    app.run(host='0.0.0.0', port=8080, debug=False)