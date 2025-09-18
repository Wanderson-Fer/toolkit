## **Playlist Generator CLI – Usage and Notes**

### Description
---

[[Playlist Generator]] is a simple tool that generates `.m3u` playlists from a folder containing `.mp4` files.  
It scans the specified directory, collects all `.mp4` files, and creates a `.m3u` playlist using either the folder name or a custom name provided by the user.

### **Current Usage (Interactive)**

---
```bash
playlist-gen
```

Typical flow:

1. The script prompts for the folder path containing `.mp4` files:

```
    Insert the folder name (path):
```    

2. Validates whether the path exists and contains `.mp4` files.

3. Asks for the playlist name (optional; defaults to the folder name):

```
    Type the name for the playlist (current: <folder_name>):
```    

4. Creates the `.m3u` playlist in the same directory as the specified folder.

### **Example**
---

```bash
playlist-gen
Insert the folder name (path): ~/Videos/MySeries
Type the name for the playlist (current: MySeries): FavoriteSeries
Playlist created: ~/Videos/FavoriteSeries.m3u
```

### **Notes for Future Improvements**
---

When implementing `argparse` or another command-line parser, you could:

1. **Allow direct arguments** to avoid interactive input:

```bash
    playlist-gen /path/to/folder -o PlaylistName
```    

2. **Add advanced options**:

    - `-e` or `--extension` to include other formats (`.mp4`, `.mkv`, `.avi`, etc.).
    - `-r` or `--recursive` to include files in subfolders.
    - `-p` or `--playlist-path` to specify where to save the `.m3u`.
    
3. **Provide more detailed log messages**:

    - Show how many files were found.
    - Warn if any file already exists in the playlist.

4. **Ensure cross-platform compatibility**:

    - Automatically handle path separators (`/` vs `\`).
    - Handle permissions issues on Linux/Windows.

5. **Enhance CLI usability**:

    - Display help with `-h` or `--help`.
    - Validate invalid arguments and provide friendly error messages.

### Author
---

- [Wanderson Fernandes](https://github.com/Wanderson-Fer)
