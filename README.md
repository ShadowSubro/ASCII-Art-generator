# 🎨 ASCII Art Generator  

A fun Python project that transforms your text into beautiful ASCII art with random fonts and colors. Each run generates unique ASCII art and saves it into a new file.  

---

## 🚀 Features  
- Converts user input into ASCII art.  
- Uses **random fonts** from `pyfiglet`.  
- Adds **colored output** with `colorama`.  
- Automatically saves each generated art into a new `.txt` file (`ascii_art_1.txt`, `ascii_art_2.txt`, etc.).  
- Ensures files are never overwritten.  

---

## 🛠️ Requirements  
All dependencies are listed in `requirements.txt`:  

```
colorama==0.4.6  
pyfiglet==1.0.4  
```  

Install them with:  

```bash
pip install -r requirements.txt
```  

---

## 📂 Project Structure  
```
.
├── Ascii_art_generator.py   # Main script
├── requirements.txt         # Dependencies
└── ascii_art_X.txt          # Auto-generated files (on running the script)
```  

---

## ▶️ Usage  

Run the script:  

```bash
python Ascii_art_generator.py
```  

Type your text when prompted:  

```
>>> Hello World
```  

Example Output (random font & color):  

```
Font used - slant  

 _   _      _ _        __        __         _     _ 
| | | | ___| | | ___   \ \      / /__  _ __| | __| |
| |_| |/ _ \ | |/ _ \   \ \ /\ / / _ \| '__| |/ _` |
|  _  |  __/ | | (_) |   \ V  V / (_) | |  | | (_| |
|_| |_|\___|_|_|\___/     \_/\_/ \___/|_|  |_|\__,_|
```  

A new file will be created automatically:  

```
ascii_art_1.txt
ascii_art_2.txt
...
```

---

## 🎯 Example Use Cases  
- Fun console art for projects.  
- Fancy banners for terminal apps.  
- Personalized greetings saved as `.txt`.  

---

## 🤝 Contributing  
Pull requests and suggestions are welcome!  

---

## 📜 License  
This project is licensed under the **MIT License**.  
