import sys
import os
import pysrt
import shutil
import argparse
import shutil
from edge_tts import Communicate
import asyncio

voice           = 'zh-HK-WanLungNeural'
voice           = 'en-US-EricNeural'

async def call_speech(text,output_path,tts_engine, rate):
    
    if tts_engine.find('edge')>-1:
        communicate = Communicate(text=text, voice=voice, rate=rate)
        await communicate.save(output_path)
        print(f"Audio saved to {output_path}")
    elif tts_engine.find('local')>-1:
        engine = pyttsx.init()  # 初始化引擎
        voices = engine.getProperty('voices')
        engine.setProperty('voice',voices[2].id)
        engine.save_to_file(text, output_path)
        engine.runAndWait()



def text_to_speech(source_srt_path,voice_path,tts_engine,rate,index):
    subs = pysrt.open(source_srt_path)
    text = ""
    if not os.path.exists(voice_path):
        os.makedirs(voice_path)
    for i in range(index,len(subs)):
        print(subs[i].text_without_tags)
        asyncio.run(call_speech(subs[i].text_without_tags, voice_path+"/"+str(i)+".mp3",tts_engine, rate))
        

#set input folder
source_path = "source"
output_path = "output"
voice_path = sys.argv[1]+"_voice"
os.makedirs(source_path+"/"+voice_path , exist_ok=True)
text_to_speech(source_path+"/"+sys.argv[1],source_path+"/"+voice_path,"edge","+0%",0)