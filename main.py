import time
import pygame
import random
import os

# ------------------------------ SETTINGS -------------------------------
# this is the directory songs are played from
# by default it's the folder named 'memes' in the same directory as this file
memes_dir = os.path.join(os.path.dirname(__file__), 'memes')

# max songs playing at once (128 is fine)
max_songs_at_once = 12

# how often new songs are playing
# 'random' means a random amount between 0 or 1
# you can also give it a number, and it'll play that often
new_song_interval = 1
print(new_song_interval)
# new_song_interval = 0.7

# this is if the volume for every meme should be random
# technically it changes the volume of a sound
# meaning if 2 of the sound is playing at once, it will change both of those sounds volumes
# but since there's over 150 songs, that should be pretty rare
random_volume = True


# ------------------------------ CODE ------------------------------

# telling the user they can change settings by altering the code
print('\nYou can change settings by editing the python file! There\'s a settings section that (hopefully) should be pretty easy to understand.')
if new_song_interval == 'random':
    print('Currently, a new song is being played every 0-1 seconds. (A random number between 0 and 1)')
else:
    print(f'Currently, a new song is being played every {new_song_interval} seconds.')

# memes is the filename of every song in the directory
memes = os.listdir(memes_dir)

pygame.mixer.init()

# loading the sounds into memory
sounds = []
for sound in memes:
    # only adding it if it's an audio file (.mp3, .wav, .m4a
    if sound.__contains__('.mp3') or sounds.__contains__('.m4a') or sounds.__contains__('.wav'):
        # loading the song into memory
        sounds.append(pygame.mixer.Sound(os.path.join(memes_dir, sound)))

# setting the maximum number of songs at once
pygame.mixer.set_num_channels(max_songs_at_once)


# play overlapping sounds in a loop
while True:
    # choosing what song to play
    song_int = random.randint(0, len(sounds) - 1)

    # changing the volume if enabled
    if random_volume:
        sounds[song_int].set_volume(random.random())

    # playing the song
    sounds[song_int].play()  # this doesn't stop previous sounds

    print(song_int)

    # waiting the interval of whatever's set
    # waiting a random amount if the new song interval is set to random
    if new_song_interval == 'random':
        time.sleep(random.random())
    # waiting the specific amount
    else:
        time.sleep(new_song_interval)
