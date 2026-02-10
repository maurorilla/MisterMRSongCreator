make a python+flask+mvc+sql alchemy+sqllite +html5+ tailwind dark theme.
The idea is a web application that:
 - Create a project with id, song name, and description ,song style, song text and notes and ollama model from a dropdownlist.
 - the sytem connect to ollama with standard port and get the list of available models.
 - When the user press the button generate it call the model asking to generate a song with the style and the description and the result is set on the song text.
 The user can edit and save the data inline also the song text.
 The user can clic on generate audio and the system will call ComfyUI with the workflow.json , passing the values
 
 #SONG-STYLE# => replace with the song style
 #SONG-TEXT# => replace with the song text
 #OUTPUT# => write a relative path like \song\music_
    comfyui will generate a file under the folder Z:\ComfyUI\ComfyUI\output\song\ that start with music_ and a progressive number in .mp3 format.
    Just copy the file to the songs folder with the music_<id>.mp3
 123456790 =>replace with a random Seed number

 Trought the interface is possible to check the missing songs and to play them.
 Also for each song I can upload a square image to show it better.
 On the home I can see card with image and song, I can add edit and update.
 Also each song has a status =>Idea, draft, work in progress, completed, cancel
 neel a cool and nice interface