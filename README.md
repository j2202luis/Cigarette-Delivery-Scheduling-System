# Surigao Del Norte (SDN) Distributor

A complete B2B Distribution Scheduling System.

## How to run in VS Code without errors

1. **Open the project foldering in VS Code**:
   Drag and drop the project folder into Visual Studio Code.
   OR open terminal/command prompt and run:
   ```bash
   cd path/to/project
   code .
   ```

2. **Install dependecies**:
   Open a terminal in VS Code (Terminal > New Terminal) and run:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm run dev
   ```
   This will start the Vite development server. It will provide a local URL like `http://localhost:3000`. You can Ctrl+Click (or Cmd+Click on Mac) this URL to open it in your browser.

4. **Building for Production**:
   To compile the app for production (deploying to a server):
   ```bash
   npm run build
   ```
   This command creates an optimized, minified version of the application in the `dist` folder.

5. **Deploying the app**:
   Since this is a Vite (React) Single Page Application using `localStorage` for its database, you can deploy the `dist` folder to any static hosting service easily.
   - **Vercel / Netlify**: Simply link your GitHub repository, set the build command to `npm run build`, and the output directory to `dist`.
   - **Firebase Hosting**: Run `npm install -g firebase-tools`, then `firebase init hosting`, and finally `firebase deploy`. Replace the public directory with `dist`.

## Credentials to Access
Main Super Administrator:
- Username: `admin@gmail.com`
- Password: `admin2026`

Other Administrators & Courier Riders:
- They must manually register an account using the **"Request Account"** tab on the login screen.
- After registering, the Main Admin (`admin@gmail.com`) must log in and approve the pending account from the "Account Registrations" section before they are permitted to log in.
