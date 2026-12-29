# Partner Registration System 🤝

A simple, pure HTML/JavaScript partner registration system with duplicate detection using Supabase.

![Status](https://img.shields.io/badge/Status-Active-success)
![HTML](https://img.shields.io/badge/HTML-Only-orange)
![No Backend](https://img.shields.io/badge/Backend-None-blue)

## ✨ Features

- **100% Frontend** - Works entirely in the browser, no backend required
- **Duplicate Detection** - Automatically detects and counts duplicate registration attempts
- **Real-time Updates** - Auto-refreshes every 10 seconds
- **Beautiful UI** - Modern, responsive design with animations
- **Persistent Config** - Saves your database connection in browser storage
- **Statistics Dashboard** - See total partners, attempts, and duplicates

## 🚀 Quick Start

1. **Open the app:** 
   - Local: Open `index.html` in your browser
   - Online: Visit your deployed URL

2. **Configure Database:**
   - Enter your Supabase URL: `https://glaknamdycwwufwhbbpz.supabase.co`
   - Enter your Supabase anon key (get from Supabase dashboard)
   - Click "Connect to Database"

3. **Start Registering:**
   - Fill in partner details
   - Click "Register Partner"
   - Try registering the same email twice to see the duplicate detection! 😂

## 📊 Database Setup

Run this SQL in your Supabase SQL Editor:

```sql
CREATE TABLE IF NOT EXISTS partners (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(50),
    company VARCHAR(255),
    registration_count INTEGER DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_partners_email ON partners(email);
CREATE INDEX IF NOT EXISTS idx_partners_name ON partners(name);
```

## 🔑 Get Your Supabase Credentials

1. Go to: https://supabase.com/dashboard
2. Select your project
3. Go to **Settings** → **API**
4. Copy:
   - **Project URL** (e.g., `https://xxx.supabase.co`)
   - **anon public** key (starts with `eyJ...`)

## 📁 Project Structure

```
Registration/
├── index.html          # Complete application (all-in-one file)
├── README.md          # This file
└── .gitignore         # Git ignore rules
```

## 🎯 How It Works

### First Registration
When you register someone for the first time:
```
✅ Successfully registered John Doe!
```

### Duplicate Registration  
When you try to register the same email again:
```
⚠️ Sorry! The person you're trying to register (John Doe) 
has been registered 2 times. Please try to register another person! 😂
```

## 🌐 Deployment

### Deploy to Vercel

1. Push to GitHub
2. Import project to Vercel
3. Deploy
4. Done! No environment variables needed

### Deploy to Netlify

1. Drag and drop `index.html` to Netlify
2. Done!

### Deploy Anywhere

Just host the `index.html` file on any static hosting service:
- GitHub Pages
- Cloudflare Pages
- Firebase Hosting
- AWS S3
- Or any web server

## 🔒 Security

- Uses Supabase's built-in Row Level Security (RLS)
- API key is stored in browser localStorage
- No server-side code means no server vulnerabilities
- All communication over HTTPS

## 💡 Tips

- **Credentials saved**: Your Supabase credentials are saved in browser storage
- **Clear saved data**: Clear browser localStorage to reset configuration
- **Multiple devices**: Enter credentials once per device/browser
- **Offline**: Won't work offline (needs Supabase connection)

## 🐛 Troubleshooting

### "Connection failed"
- Check your Supabase URL and key are correct
- Verify your Supabase project is active
- Check browser console for detailed errors

### "No partners showing"
- Make sure the `partners` table exists in Supabase
- Run the SQL setup script above
- Check browser console for errors

### "Can't register partners"
- Verify database connection is active (green badge)
- Check Supabase table permissions
- Look for errors in browser console

## 📝 License

MIT License - Use freely!

## 🎉 Credits

Built with:
- Pure HTML/CSS/JavaScript
- [Supabase](https://supabase.com) - Database platform
- Love and humor 😂

---

**Live Demo:** [Your Deployment URL]

**Made with ❤️ for dealing with government registration requirements! 😂**
