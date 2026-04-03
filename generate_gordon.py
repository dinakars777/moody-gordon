import os
import subprocess
import time

lines = {
    "slap": [
        "You absolute donkey! What are you doing!?", 
        "Are you out of your mind?! You're going to break it!", 
        "Wake up! The battery is raw!", 
        "My gran could type softer than that, and she's dead!"
    ],
    "usb_in": [
        "Finally! Some fresh ingredients!", 
        "In it goes! Let's get this service started!",
        "Stunning. Absolutely beautiful.",
        "Right, let's see what absolute rubbish you've brought me this time."
    ],
    "usb_out": [
        "Get that absolute garbage out of my port!", 
        "It's RAW! The whole drive is RAW!",
        "Unbelievable. You're pulling it out already?",
        "Eject safely you absolute muppet!"
    ],
    "charger_in": [
        "Yes, chef! Thank god for that!", 
        "Finally! I was starving to death in here!",
        "Beautiful. Just look at that power flow."
    ],
    "charger_out": [
        "What are you doing?! We are in the middle of dinner service!", 
        "You're unplugging me? Absolute disaster!",
        "Shut it down! The power is gone!"
    ],
    "battery_low": [
        "I'm literally starving here!", 
        "Where is the power?! I need power, you donkey!",
        "This battery is dryer than a camel's arse!"
    ],
    "battery_crit": [
        "Shut it down! We are done!", 
        "This is the worst technical performance I have ever seen in my life!",
        "It's over! I am shutting this entire operation down!"
    ],
    "lid_close": [
        "Shut it down! Dinner service is over!", 
        "Finally, get out of my sight.",
        "Good riddance."
    ],
    "lid_open": [
        "Right, let's see what disaster you're cooking up today.", 
        "You again? Unbelievable.",
        "Back to work! Come on!"
    ],
    "headphones_in": [
        "Oh, keeping it private now are we?",
        "Thank god. I didn't want to hear that anyway."
    ],
    "headphones_out": [
        "Loud and clear, chef!",
        "Broadcasting this rubbish to the whole kitchen?!"
    ],
    "display_in": [
        "Look at the size of that display! Absolutely stunning.",
        "Finally! A proper canvas to work on!"
    ],
    "display_out": [
        "Oh so we're back to the little screen? Disappointing.",
        "Shrinking it down, are we?"
    ]
}

voice = "en-GB-RyanNeural"  # Professional British male
base_path = "audio"

for event, phrases in lines.items():
    event_path = os.path.join(base_path, event)
    os.makedirs(event_path, exist_ok=True)
    
    for i, phrase in enumerate(phrases):
        file_path = os.path.join(event_path, f"{i}.mp3")
        
        rate = "+15%"
        pitch = "+5Hz"

        print(f"Generating Gordon {file_path}: {phrase}")
        cmd = [
            "/Users/dinakar/Desktop/Antigravity/OpenSource/moody/.venv/bin/edge-tts",
            "--voice", voice,
            "--rate", rate,
            "--pitch", pitch,
            "--text", phrase,
            "--write-media", file_path
        ]
        time.sleep(0.5)
        subprocess.run(cmd)

print("Gordon Audio generation complete.")
