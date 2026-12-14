import os,qrcode
url="https://github.com/q1z2q3-debug/daokedao-yunhui/releases/download/apk-v0.1.1/daokedao-yunhui-v0.1.1.apk"
os.makedirs("docs/assets/apk-qr",exist_ok=True)
q=qrcode.QRCode(box_size=10,border=8,error_correction=qrcode.constants.ERROR_CORRECT_M)
q.add_data(url);q.make(fit=True)
n=q.modules_count+16;bs=max(10,-(-1000//n))
q.make_image(fill_color="black",back_color="white").resize((n*bs,n*bs),0).save("docs/assets/apk-qr/yunhui.png")
print("qr ok",url)
