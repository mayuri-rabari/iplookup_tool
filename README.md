# 🔍 IP Lookup Tool

A lightweight and developer-friendly IP Intelligence tool that lets you quickly look up **geolocation**, **ISP**, **organization**, **timezone**, and other network metadata for any public IP.  
It also detects **private IPs** and automatically switches to the user's **public IP** for accurate results.

---

## ✨ Features

- Detects **public** and **private** IP addresses  
- Automatically resolves private IPs to **actual public IP**  
- Shows detailed IP information:
  - Country, Region, City  
  - Latitude & Longitude  
  - Timezone  
  - ISP & Organization  
  - AS Number  
- Clean and responsive UI  
- Fast IP intelligence API lookup  

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/ip-lookup-tool.git
cd ip-lookup-tool
Install dependencies:

npm install


Run locally:

npm run dev


Build for production:

npm run build

🧠 How It Works

User enters an IP (or leaves blank to detect user IP)

Tool checks if the IP is private

If private → shows a warning and uses the public IP instead

Fetches IP details from the geolocation API

Displays complete metadata on the UI

(No threat score is shown because the feature is disabled.)

📘 Usage
Lookup any IP:

Enter an IP address

Click Lookup

View details like:

IP

Country, Region, City

Timezone

Coordinates

ISP & Organization

AS Number

No IP entered?

The tool automatically fetches your public IP.

🛠 Tech Stack

HTML, CSS, JavaScript / React

Vite (optional, depending on your setup)

IP Geolocation API
