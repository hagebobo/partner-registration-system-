# Deployment Guide - Vercel

This guide will help you deploy the Partner Registration System to Vercel.

## Prerequisites

- A GitHub account (you already have this ✅)
- A Vercel account (free tier available)
- A Supabase project with the database set up

## Step-by-Step Deployment

### 1. Set Up Supabase (If Not Done Already)

1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project
3. Go to **SQL Editor** and run this SQL:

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

4. Go to **Settings** → **API** and copy:
   - `Project URL` (SUPABASE_URL)
   - `anon/public` key (SUPABASE_KEY)

### 2. Deploy to Vercel

#### Option A: Deploy via Vercel Website (Easiest)

1. **Sign up/Login to Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Click "Sign Up" and choose "Continue with GitHub"
   - Authorize Vercel to access your GitHub account

2. **Import Your Repository:**
   - Click "Add New..." → "Project"
   - Find your repository: `partner-registration-system-`
   - Click "Import"

3. **Configure the Project:**
   - **Framework Preset:** Select "Other"
   - **Root Directory:** Leave as `./` (default)
   - **Build Command:** Leave empty
   - **Output Directory:** Leave empty

4. **Add Environment Variables:**
   Click "Environment Variables" and add:
   - `SUPABASE_URL` = your Supabase project URL
   - `SUPABASE_KEY` = your Supabase anon key

5. **Deploy:**
   - Click "Deploy"
   - Wait for the deployment to complete (usually 1-2 minutes)
   - You'll get a URL like: `https://partner-registration-system-xxxx.vercel.app`

#### Option B: Deploy via Vercel CLI

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   cd c:\Users\user\Downloads\Registration
   vercel
   ```

4. **Follow the prompts:**
   - Set up and deploy? Yes
   - Which scope? Choose your account
   - Link to existing project? No
   - What's your project's name? partner-registration-system
   - In which directory is your code located? ./

5. **Add environment variables:**
   ```bash
   vercel env add SUPABASE_URL
   vercel env add SUPABASE_KEY
   ```

6. **Deploy to production:**
   ```bash
   vercel --prod
   ```

### 3. Test Your Deployment

Once deployed, test your API:

```bash
# Replace with your actual Vercel URL
curl https://your-app.vercel.app/

# Test registration
curl -X POST "https://your-app.vercel.app/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "company": "Acme Corp"
  }'
```

Or visit in your browser:
- API Docs: `https://your-app.vercel.app/docs`
- Root endpoint: `https://your-app.vercel.app/`

### 4. Set Up Custom Domain (Optional)

1. In Vercel dashboard, go to your project
2. Click "Settings" → "Domains"
3. Add your custom domain
4. Follow the DNS configuration instructions

## Important Notes

### Vercel Limitations
- **Serverless Functions:** Each function has a 10-second execution timeout on the free tier
- **Cold Starts:** First request after inactivity may be slower
- **Function Size:** Maximum 50MB deployment size (we're well under this)

### Environment Variables
Your `.env` file is not deployed (it's in `.gitignore`). All environment variables must be set in Vercel's dashboard or CLI.

### API Endpoints
All your FastAPI endpoints will be available:
- `GET /` - API information
- `POST /register` - Register a partner
- `GET /partners` - Get all partners
- `GET /partners/{email}` - Get specific partner
- `GET /stats` - Get statistics
- `GET /docs` - Interactive API documentation

### Updating Your Deployment
Every time you push to the `main` branch on GitHub, Vercel will automatically redeploy your application.

## Troubleshooting

### "Module not found" Error
Make sure all dependencies are in `requirements.txt` and the file is at the root level.

### Database Connection Error
- Verify your Supabase credentials in Vercel environment variables
- Ensure your Supabase project is running
- Check that the `partners` table exists

### API Not Responding
- Check Vercel function logs in the dashboard
- Verify the deployment completed successfully
- Test with the `/` endpoint first

### CORS Issues
The API already has CORS middleware configured to allow all origins. If you need to restrict this:
- Edit `main.py`
- Modify the `allow_origins` parameter in `CORSMiddleware`

## Monitoring

View your deployment logs:
1. Go to Vercel dashboard
2. Select your project
3. Click on a deployment
4. View "Runtime Logs" for function execution logs

## Resources

- [Vercel Documentation](https://vercel.com/docs)
- [Vercel Python Runtime](https://vercel.com/docs/functions/serverless-functions/runtimes/python)
- [Supabase Documentation](https://supabase.com/docs)

---

**Your Deployment:**
- Repository: https://github.com/hagebobo/partner-registration-system-
- Vercel Dashboard: https://vercel.com/dashboard

After deployment, your API will be live at: `https://partner-registration-system-xxxx.vercel.app` 🚀
