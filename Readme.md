# How to use this RAG Ai Teaching Assistance on your own data 
## step 1 - collect your data
Move all your video files to the video folder

## step 2 - Convert to mp3

## step 3 - Convert mp3 to json
Convert all the mp3 files to json by running mp3_to_json

## step 4 - Convert the json files to vector 
Use the file preprocessing_json to convert the json files to a dataframe with embedding and save it as a joblib pickle 

## step 5 - Prompt generation and feedind to llm 
Read the joblib file and load it into the memory. then create a relevent prompt as per the user query and feed it to the llm