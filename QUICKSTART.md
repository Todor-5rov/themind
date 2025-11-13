# 🚀 Quick Start Guide - The Mind

Get up and running in 5 minutes!

## ⚡ Super Fast Setup

### Prerequisites Check
- [ ] Python 3.8+ installed → `python --version`
- [ ] Node.js 14+ installed → `node --version`
- [ ] npm installed → `npm --version`

---

## 🎮 3-Step Setup

### Step 1️⃣: Install Backend Dependencies
```bash
pip install -r requirements.txt
```

### Step 2️⃣: Install Frontend Dependencies
```bash
cd client
npm install
cd ..
```

### Step 3️⃣: You're Ready! 🎉

---

## 🏃 Running the Game

### Method A: Using Scripts (Easiest)

#### **Windows:**
1. Double-click `start_server.bat` (or run in terminal)
2. Open a new terminal and double-click `start_client.bat`

#### **Mac/Linux:**
```bash
# Terminal 1 (Server)
chmod +x start_server.sh
./start_server.sh

# Terminal 2 (Client)
chmod +x start_client.sh
./start_client.sh
```

### Method B: Manual Start

#### **Terminal 1 - Start Server:**
```bash
python server.py
```

#### **Terminal 2 - Start Client:**
```bash
cd client
npm start
```

---

## 🎯 Playing the Game

1. **Browser opens automatically** at http://localhost:3000
2. **Enter your name** (e.g., "Alice")
3. **Server address:**
   - Same computer: `localhost:8000`
   - LAN (other computers): `192.168.x.x:8000`
4. **Click "Join Game"**
5. Wait for 2-4 players to join
6. **Everyone clicks "Ready to Play"**
7. **Game starts automatically!** 🎲

---

## 🌐 Playing Over LAN (Multiple Computers)

### Host Computer:
1. Find your IP address:
   - **Windows:** Open CMD → `ipconfig` → Look for "IPv4 Address"
   - **Mac/Linux:** Open Terminal → `ifconfig` or `ip addr`
   - Example: `192.168.1.100`

2. Start server: `python server.py`

3. Share your IP with other players: `192.168.1.100:8000`

### Player Computers:
1. Start client: `cd client && npm start`
2. Enter name and host's IP: `192.168.1.100:8000`
3. Click "Join Game"

### Firewall Note:
Make sure port 8000 is allowed through your firewall!

---

## 🎮 Game Controls

| Action | How To |
|--------|--------|
| **Play a card** | Click on the card |
| **Vote for Shuriken** | Click "Use Shuriken" button |
| **Cancel vote** | Click "Cancel Vote" |
| **New game** | Click "Play Again" after game ends |

---

## 🐛 Common Issues

### "Connection failed"
- ✅ Make sure server is running first
- ✅ Check server address (no `http://`, just `hostname:port`)
- ✅ Verify firewall allows port 8000

### "Name already taken"
- ✅ Each player needs a unique name
- ✅ Choose a different name

### "Game is full"
- ✅ Maximum 4 players allowed
- ✅ Wait for a spot to open

### Can't connect from another computer
- ✅ Ensure all computers are on same WiFi/network
- ✅ Use correct IP address (not 127.0.0.1 or localhost)
- ✅ Disable firewall temporarily to test

---

## 📊 Game Rules Cheat Sheet

- **Objective:** Play all cards 1-100 in ascending order
- **No talking!** Use intuition and timing
- **Lives:** Start with # of players, lose 1 for wrong card order
- **Shurikens:** Discard everyone's lowest card (all must agree)
- **12 Levels:** Each level = more cards per player
- **Win:** Complete all 12 levels
- **Lose:** Run out of lives

---

## 🎉 You're All Set!

Have fun playing The Mind! May your team's intuition be strong! 🧠✨

---

**Need more help?** Check the full [README.md](README.md) for detailed documentation.


