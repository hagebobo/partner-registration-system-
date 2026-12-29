# Quick Setup for app.html

To use the Partner Registration System with automatic connection:

1. **Get your Supabase Anon Key:**
   - Go to: https://supabase.com/dashboard/project/glaknamdycwwufwhbbpz/settings/api
   - Copy the `anon` `public` key (starts with `eyJ...`)

2. **Edit `public/app.html`:**
   - Find line 237: `const SUPABASE_KEY = 'YOUR_SUPABASE_ANON_KEY_HERE';`
   - Replace `YOUR_SUPABASE_ANON_KEY_HERE` with your actual key

3. **Commit and push:**
   ```bash
   git add public/app.html
   git commit -m "Configure Supabase credentials"
   git push
   ```

4. **Access the app:**
   - https://partner-registration-system-i64x010bg-hagebobos-projects.vercel.app/app.html

Done! The app will connect automatically!
