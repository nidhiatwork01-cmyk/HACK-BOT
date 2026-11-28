# 🚀 EXACT Deployment Steps - Step by Step

## 📋 Prerequisites Checklist

Before starting, make sure:
- [ ] Your code is pushed to GitHub
- [ ] You have accounts on:
  - [ ] Render.com (for backend)
  - [ ] Vercel.com (for frontend)
- [ ] Both accounts are connected to your GitHub

---

## 🔧 PART 1: Deploy Backend to Render

### Step 1: Go to Render Dashboard
1. Open: https://dashboard.render.com
2. **Sign up** (if new) or **Log in**
3. Click **"New +"** button (top right)
4. Select **"Web Service"**

### Step 2: Connect GitHub Repository
1. Click **"Connect account"** or **"Connect GitHub"**
2. Authorize Render to access your GitHub
3. Select your repository: **`HACK-BOT`** or **`nidhiatwork01-cmyk/HACK-BOT`**
4. Click **"Connect"**

### Step 3: Configure Backend Service
Fill in these **EXACT** values:

**Basic Settings:**
- **Name**: `event-nav-backend`
- **Region**: Choose closest to you (e.g., `Oregon (US West)`)
- **Branch**: `main`
- **Root Directory**: `backend` ⚠️ **IMPORTANT!**
- **Runtime**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`

**Environment Variables** (Click "Add Environment Variable" for each):
1. **Key**: `SECRET_KEY`
   - **Value**: Click "Generate" or use: `your-secret-key-change-in-production-2024`
2. **Key**: `KSAC_SECRET_KEY`
   - **Value**: `hiiamfromksac`
3. **Key**: `FACULTY_SECRET_KEY`
   - **Value**: `faculty-secret-2024`
4. **Key**: `SOCIETY_PRESIDENT_SECRET_KEY`
   - **Value**: `society-secret-2024`
5. **Key**: `ADMIN_SECRET_KEY`
   - **Value**: `admin-secret-2024`
6. **Key**: `PORT`
   - **Value**: `10000`
7. **Key**: `PYTHON_VERSION`
   - **Value**: `3.11.0`

### Step 4: Create Service
1. Scroll down
2. Click **"Create Web Service"**
3. **Wait 3-5 minutes** for deployment

### Step 5: Get Your Backend URL
1. Once deployment completes, you'll see:
   - **Status**: "Live" (green)
   - **URL**: `https://event-navigator-backend.onrender.com`
2. **Copy this URL** - you'll need it for frontend!

### Step 6: Test Backend
1. Open: `https://event-navigator-backend.onrender.com/`
2. Should see: `{"message": "Events Navigator Backend API", ...}`
3. If you see this → ✅ Backend is working!

---

## 🎨 PART 2: Deploy Frontend to Vercel

### Step 1: Go to Vercel Dashboard
1. Open: https://vercel.com
2. **Sign up** (if new) or **Log in** with GitHub
3. Click **"Add New..."** → **"Project"**

### Step 2: Import GitHub Repository
1. Find your repository: **`HACK-BOT`** or **`nidhiatwork01-cmyk/HACK-BOT`**
2. Click **"Import"**

### Step 3: Configure Project Settings
Fill in these **EXACT** values:

**Project Settings:**
- **Project Name**: `event-navigator` (or `events-navigator` if taken)
  - ⚠️ Use only letters, numbers, underscores
  - ❌ NO hyphens, spaces, or special characters
- **Framework Preset**: `Vite` (should auto-detect)
- **Root Directory**: `frontend` ⚠️ **IMPORTANT!**
- **Build Command**: Leave empty (or `npm run build`)
- **Output Directory**: `dist`
- **Install Command**: Leave empty (or `npm install`)

### Step 4: Add Environment Variable
**BEFORE clicking "Deploy":**

1. Click **"Environment Variables"** section
2. Click **"Add"** or **"Add New"**
3. Enter:
   - **Key**: `VITE_API_URL`
   - **Value**: `https://event-navigator-backend.onrender.com/api`
   - **Environments**: 
     - ✅ Production
     - ✅ Preview
     - ✅ Development
4. Click **"Save"**

### Step 5: Deploy
1. Scroll down
2. Click **"Deploy"** button
3. **Wait 1-2 minutes** for deployment

### Step 6: Get Your Frontend URL
1. Once deployment completes, you'll see:
   - **Status**: "Ready" (green)
   - **URL**: `https://event-navigator-[id].vercel.app`
2. **Click "Visit"** to open your site!

---

## ✅ PART 3: Verify Everything Works

### Test 1: Backend
1. Open: `https://event-navigator-backend.onrender.com/`
2. ✅ Should see JSON response
3. Open: `https://event-navigator-backend.onrender.com/health`
4. ✅ Should see: `{"status": "healthy"}`

### Test 2: Frontend
1. Open your Vercel URL
2. ✅ Should see your app homepage
3. Press **F12** → **Console** tab
4. ✅ Should see NO errors about "localhost"
5. ✅ Should see NO "Network error" messages

### Test 3: Connection
1. On your frontend, try to:
   - View events
   - Register a new account
   - Login
2. ✅ All should work without errors!

---

## 🆘 Troubleshooting

### Backend Issues

**Problem**: Backend shows "Build failed"
- **Fix**: Check Render logs
- **Common issue**: Missing dependency in `requirements.txt`
- **Solution**: Make sure `gunicorn==21.2.0` is in `requirements.txt`

**Problem**: Backend shows "Service unavailable"
- **Fix**: Wait 50 seconds (free tier spin-up)
- **Solution**: First request is slow, subsequent are fast

**Problem**: Backend URL returns 404
- **Fix**: Make sure Root Directory is set to `backend`
- **Solution**: Check Render settings → Root Directory

### Frontend Issues

**Problem**: Frontend shows "Network error"
- **Fix**: Check if `VITE_API_URL` is set in Vercel
- **Solution**: 
  1. Go to Vercel → Settings → Environment Variables
  2. Add `VITE_API_URL` = `https://event-navigator-backend.onrender.com/api`
  3. Redeploy

**Problem**: Frontend tries to connect to `localhost:5000`
- **Fix**: Environment variable not set or not redeployed
- **Solution**: Set `VITE_API_URL` and redeploy

**Problem**: "Project already exists" error
- **Fix**: Use a different project name
- **Solution**: Try `events-navigator-kiit` or `event-navigator-v2`

---

## 📝 Quick Reference

### Backend URL Format:
```
https://[service-name].onrender.com
```

### Frontend URL Format:
```
https://[project-name]-[id].vercel.app
```

### Environment Variables Needed:

**Render (Backend):**
- `SECRET_KEY`
- `KSAC_SECRET_KEY`
- `FACULTY_SECRET_KEY`
- `SOCIETY_PRESIDENT_SECRET_KEY`
- `ADMIN_SECRET_KEY`
- `PORT` = `10000`
- `PYTHON_VERSION` = `3.11.0`

**Vercel (Frontend):**
- `VITE_API_URL` = `https://event-navigator-backend.onrender.com/api`

---

## 🎯 Final Checklist

After deployment, verify:

- [ ] Backend is "Live" on Render
- [ ] Backend URL works: `https://event-navigator-backend.onrender.com/`
- [ ] Frontend is "Ready" on Vercel
- [ ] Frontend URL works and shows your app
- [ ] `VITE_API_URL` is set in Vercel
- [ ] Can register new users
- [ ] Can login
- [ ] Events load successfully
- [ ] No errors in browser console

---

## 🚀 You're Done!

Once all checkboxes are ✅, your app is fully deployed and working!

**Your Live URLs:**
- **Backend**: `https://event-navigator-backend.onrender.com`
- **Frontend**: `https://event-navigator-[id].vercel.app`

---

**Need help?** Check the logs in Render/Vercel dashboards for specific errors!




