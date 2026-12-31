#!/bin/bash
# Uso, na pasta de trabalho: bash fechar.sh /caminho/do/repo/videos/NN  (precisa de h.mp4, v.mp4 e ciclo.wav)
D=$1; N=$(( $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 h.mp4) / 2 ))
enc(){ ffmpeg -v error -y -i $1 -vf "trim=start_frame=$2:end_frame=$3,setpts=PTS-STARTPTS" -c:v libx264 -preset faster -crf 19 -maxrate $4 -bufsize 10M -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -video_track_timescale 15360 $5; }
(enc h.mp4 0 $N 5.7M $D/loop-1.mp4; enc h.mp4 $N 999999 5.7M $D/loop-2.mp4) & (enc v.mp4 0 $N 4.2M $D/tiktok-loop-1.mp4; enc v.mp4 $N 999999 4.2M $D/tiktok-loop-2.mp4) & wait
ffmpeg -v error -y -i ciclo.wav -c:a libopus -b:a 192k $D/musica.opus
(cd $D/../.. && python3 producao/som_tiktok.py $(basename $D)); ls -la $D
