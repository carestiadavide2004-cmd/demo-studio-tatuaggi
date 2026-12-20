#!/bin/zsh
# Uso: zsh _strumenti/video.sh <video-sorgente.mp4> <cartella-sito>
# Sorgente: Pexels 4125984 (https://www.pexels.com/download/video/4125984/), 4096x2160 25 fps.
# Loop con dissolvenza invisibile (come Zeta), CFR 25 fps, H.264, senza audio, faststart.
SRC=$1; SITE=$2; V=$SITE/assets/video; mkdir -p $V
SS=2; L=10; F=0.8
loop() { # $1 crop  $2 scala  $3 crf  $4 maxrate  $5 uscita
  ffmpeg -nostdin -v error -y -ss $SS -t $L -i $SRC -filter_complex \
  "[0:v]setpts=PTS-STARTPTS,crop=${1},scale=${2}:flags=lanczos,fps=25,setsar=1,format=yuv420p,split[a][b];[a]trim=start=$F,setpts=PTS-STARTPTS[m];[b]trim=end=$F,setpts=PTS-STARTPTS[h];[m][h]xfade=transition=fade:duration=${F}:offset=$(( L - 2*F )),format=yuv420p[out]" \
  -map '[out]' -an -c:v libx264 -preset slow -crf $3 -maxrate $4 -bufsize $4 -profile:v high -level:v 4.1 \
  -pix_fmt yuv420p -r 25 -fps_mode cfr -g 50 -movflags +faststart $5
}
loop 3840:2160:128:0 1920:1080 21 3600k $V/hero-orizzontale.mp4
loop 1215:2160:1440:0 1080:1920 25 1800k $V/hero-verticale.mp4
for n in orizzontale verticale; do
  ffmpeg -nostdin -v error -y -ss 1 -i $V/hero-$n.mp4 -frames:v 1 $SITE/_strumenti/_poster-$n.png
done
cwebp -quiet -m 6 -q 74 -resize 1920 0 $SITE/_strumenti/_poster-orizzontale.png -o $V/hero-orizzontale-1920.webp
cwebp -quiet -m 6 -q 74 -resize 1280 0 $SITE/_strumenti/_poster-orizzontale.png -o $V/hero-orizzontale-1280.webp
cwebp -quiet -m 6 -q 74 -resize 1080 0 $SITE/_strumenti/_poster-verticale.png -o $V/hero-verticale-1080.webp
cwebp -quiet -m 6 -q 74 -resize 640 0 $SITE/_strumenti/_poster-verticale.png -o $V/hero-verticale-640.webp
rm -f $SITE/_strumenti/_poster-*.png
ls -la $V
