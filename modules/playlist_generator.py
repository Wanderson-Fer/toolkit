#!/usr/bin/env python3

"""
    Playlist Generator can generate a `.m3u` from a folder with `.mp4`
"""

import os


if __name__=="__main__":
    print('\n----- Playlist Generator -----\n')

    folder_path = input('Insert the folder name (path): ')

    if not os.path.isdir(folder_path):
        print('Incorrect path!')
        print(f'{folder_path} is not a valid dir')
        exit(1)

    content = [file for file in os.listdir(folder_path) if file.endswith('.mp4')]

    if not content:
        print(f'mp4 file not found in {folder_path}.')
        exit(1)

    playlist_name = folder_path.rstrip('/').split('/')[-1]

    playlist_name = input(f'Type the name for the playlist (current: {playlist_name}): ') or playlist_name

    playlist_path = os.path.join(os.path.dirname(folder_path), f"{playlist_name}.m3u")
    with open(playlist_path, 'w', encoding='utf-8') as playlist:
        playlist.write("#EXTM3U\n")
        for file in content:
            playlist.write(os.path.abspath(os.path.join(folder_path, file)) + '\n')
