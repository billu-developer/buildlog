// ULTIMATE HACKATHON WINNER - Frontend JavaScript
// Real-time, AI-powered, Full-featured!

let token = localStorage.getItem('token');
let userId = localStorage.getItem('userId');
let socket;

// Initialize WebSocket
function initSocket() {
    socket = io('http://localhost:5000');
    
    socket.on('connected', (data) => {
        console.log('✅ Connected to server!', data);
    });
    
    socket.on('new_project', (data) => {
        showNotification(`🚀 New project created: ${data.project}`);
    });
    
    socket.on('progress_update', (data) => {
        showNotification(`📈 Progress updated!`);
    });
    
    socket.on('new_achievement', (data) => {
        showNotification(`🏆 Achievement unlocked: ${data.achievement}!`);
        celebrateAchievement();
    });
}

// Check if user is logged in
if (token && userId) {
    document.getElementById('mainNav').style.display = 'none';
    document.getElementById('userNav').style.display = 'flex';
    initSocket();
    showDashboard();
}

// Show notification
function showNotification(message) {
    const notif = document.getElementById('notification');
    notif.textContent = message;
    notif.classList.add('show');
    
    setTimeout(() => {
        notif.classList.remove('show');
    }, 3000);
}

// Modal functions
function showLogin() {
    document.getElementById('loginModal').classList.add('active');
}

function showRegister() {
    document.getElementById('registerModal').classList.add('active');
}

function closeModal(modalId) {
    document.getElementById(modalId).classList.remove('active');
}

// Authentication
async function register() {
    const username = document.getElementById('regUsername').value;
    const email = document.getElementById('regEmail').value;
    const password = document.getElementById('regPassword').value;
    
    if (!username || !email || !password) {
        showNotification('❌ Please fill all fields!');
        return;
    }
    
    try {
        const response = await fetch('/api/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            token = data.token;
            userId = data.user_id;
            localStorage.setItem('token', token);
            localStorage.setItem('userId', userId);
            localStorage.setItem('username', username);
            
            showNotification('✅ Account created! Welcome!');
            closeModal('registerModal');
            
            document.getElementById('mainNav').style.display = 'none';
            document.getElementById('userNav').style.display = 'flex';
            
            initSocket();
            showDashboard();
        } else {
            showNotification('❌ ' + data.error);
        }
    } catch (error) {
        showNotification('❌ Registration failed!');
    }
}

async function login() {
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    
    if (!email || !password) {
        showNotification('❌ Please fill all fields!');
        return;
    }
    
    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            token = data.token;
            userId = data.user_id;
            localStorage.setItem('token', token);
            localStorage.setItem('userId', userId);
            localStorage.setItem('username', data.username);
            
            showNotification('✅ Welcome back!');
            closeModal('loginModal');
            
            document.getElementById('mainNav').style.display = 'none';
            document.getElementById('userNav').style.display = 'flex';
            
            initSocket();
            showDashboard();
        } else {
            showNotification('❌ ' + data.error);
        }
    } catch (error) {
        showNotification('❌ Login failed!');
    }
}

function logout() {
    localStorage.clear();
    location.reload();
}

// Dashboard
async function showDashboard() {
    try {
        const response = await fetch('/api/stats', {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        const stats = await response.json();
        const username = localStorage.getItem('username');
        
        document.getElementById('content').innerHTML = `
            <div class="card glass-strong">
                <h2>👋 Welcome, ${username}!</h2>
                <p>Level ${stats.level} • ${stats.points} Points</p>
                <div class="stat-number">${stats.level}</div>
            </div>
            
            <div class="card glass-strong">
                <h2>📊 Projects</h2>
                <p>Total: ${stats.total_projects} | Completed: ${stats.completed_projects}</p>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${stats.completion_rate}%">
                        ${Math.round(stats.completion_rate)}%
                    </div>
                </div>
            </div>
            
            <div class="card glass-strong">
                <h2>🔥 Streak</h2>
                <p>Keep the momentum going!</p>
                <div class="stat-number">${stats.streak}</div>
                <p style="color: white;">Days</p>
            </div>
            
            <div class="card glass-strong">
                <h2>✅ Tasks</h2>
                <p>Total tasks completed</p>
                <div class="stat-number">${stats.total_tasks}</div>
            </div>
        `;
    } catch (error) {
        showNotification('❌ Failed to load dashboard!');
    }
}

// Projects
async function showProjects() {
    try {
        const response = await fetch('/api/projects', {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        const projects = await response.json();
        
        let html = `
            <div class="card glass-strong" style="grid-column: 1 / -1;">
                <h2>🚀 My Projects</h2>
                <button class="btn btn-success" onclick="document.getElementById('projectModal').classList.add('active')">
                    ➕ New Project
                </button>
            </div>
        `;
        
        if (projects.length === 0) {
            html += `
                <div class="card glass-strong" style="grid-column: 1 / -1; text-align: center;">
                    <h2>📝 No Projects Yet</h2>
                    <p>Create your first project to get started!</p>
                </div>
            `;
        } else {
            projects.forEach(project => {
                const priorityColors = {
                    low: '#38ef7d',
                    medium: '#ffd700',
                    high: '#ff6b6b'
                };
                
                html += `
                    <div class="card glass-strong">
                        <h2>${project.title}</h2>
                        <p>${project.description || 'No description'}</p>
                        <div style="display: flex; gap: 10px; margin: 10px 0;">
                            <span style="background: ${priorityColors[project.priority]}; padding: 5px 15px; border-radius: 20px; color: white; font-size: 0.9rem;">
                                ${project.priority.toUpperCase()}
                            </span>
                            <span style="background: rgba(255,255,255,0.2); padding: 5px 15px; border-radius: 20px; color: white; font-size: 0.9rem;">
                                ${project.category}
                            </span>
                        </div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: ${project.progress}%">
                                ${project.progress}%
                            </div>
                        </div>
                        <p style="color: rgba(255,255,255,0.7); font-size: 0.9rem; margin-top: 10px;">
                            Status: ${project.status}
                        </p>
                    </div>
                `;
            });
        }
        
        document.getElementById('content').innerHTML = html;
    } catch (error) {
        showNotification('❌ Failed to load projects!');
    }
}

async function createProject() {
    const title = document.getElementById('projectTitle').value;
    const description = document.getElementById('projectDesc').value;
    const category = document.getElementById('projectCategory').value;
    const priority = document.getElementById('projectPriority').value;
    
    if (!title) {
        showNotification('❌ Please enter a title!');
        return;
    }
    
    try {
        const response = await fetch('/api/projects', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({ title, description, category, priority })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('✅ Project created!');
            closeModal('projectModal');
            showProjects();
            
            // Clear form
            document.getElementById('projectTitle').value = '';
            document.getElementById('projectDesc').value = '';
        }
    } catch (error) {
        showNotification('❌ Failed to create project!');
    }
}

// AI Insights
async function showInsights() {
    try {
        const response = await fetch('/api/insights', {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        const insights = await response.json();
        
        let html = `
            <div class="card glass-strong" style="grid-column: 1 / -1;">
                <h2>🤖 AI-Powered Insights</h2>
                <p>Personalized recommendations based on your activity</p>
            </div>
        `;
        
        insights.forEach(insight => {
            html += `
                <div class="card glass-strong">
                    <h2>${insight.icon} ${insight.title}</h2>
                    <p>${insight.message}</p>
                </div>
            `;
        });
        
        document.getElementById('content').innerHTML = html;
    } catch (error) {
        showNotification('❌ Failed to load insights!');
    }
}

// Leaderboard
async function showLeaderboard() {
    try {
        const response = await fetch('/api/leaderboard');
        const leaders = await response.json();
        
        let html = `
            <div class="card glass-strong" style="grid-column: 1 / -1;">
                <h2>🏆 Global Leaderboard</h2>
                <p>Top performers worldwide!</p>
            </div>
            
            <div class="card glass-strong" style="grid-column: 1 / -1;">
        `;
        
        leaders.forEach((leader, index) => {
            const rankClass = index === 0 ? 'gold' : index === 1 ? 'silver' : index === 2 ? 'bronze' : '';
            const medal = index === 0 ? '🥇' : index === 1 ? '🥈' : index === 2 ? '🥉' : '';
            
            html += `
                <div class="leaderboard-item">
                    <div style="display: flex; align-items: center; gap: 15px;">
                        <span class="rank ${rankClass}">${medal || (index + 1)}</span>
                        <div>
                            <div style="color: white; font-weight: 600; font-size: 1.2rem;">
                                ${leader.username}
                            </div>
                            <div style="color: rgba(255,255,255,0.7); font-size: 0.9rem;">
                                Level ${leader.level} • ${leader.projects} projects • ${leader.streak} day streak
                            </div>
                        </div>
                    </div>
                    <div style="color: #ffd700; font-size: 1.5rem; font-weight: 900;">
                        ${leader.points} pts
                    </div>
                </div>
            `;
        });
        
        html += `</div>`;
        
        document.getElementById('content').innerHTML = html;
    } catch (error) {
        showNotification('❌ Failed to load leaderboard!');
    }
}

// Achievement celebration
function celebrateAchievement() {
    // Create confetti effect
    const colors = ['#ffd700', '#ff6b6b', '#4ecdc4', '#45b7d1', '#f7931e'];
    
    for (let i = 0; i < 50; i++) {
        setTimeout(() => {
            const confetti = document.createElement('div');
            confetti.style.position = 'fixed';
            confetti.style.left = Math.random() * window.innerWidth + 'px';
            confetti.style.top = '-20px';
            confetti.style.width = '10px';
            confetti.style.height = '10px';
            confetti.style.background = colors[Math.floor(Math.random() * colors.length)];
            confetti.style.borderRadius = '50%';
            confetti.style.zIndex = '9999';
            confetti.style.pointerEvents = 'none';
            
            document.body.appendChild(confetti);
            
            const animation = confetti.animate([
                { transform: 'translateY(0) rotate(0deg)', opacity: 1 },
                { transform: `translateY(${window.innerHeight + 20}px) rotate(${Math.random() * 720}deg)`, opacity: 0 }
            ], {
                duration: 2000 + Math.random() * 1000,
                easing: 'cubic-bezier(0.25, 0.46, 0.45, 0.94)'
            });
            
            animation.onfinish = () => confetti.remove();
        }, i * 30);
    }
}

// Auto-refresh stats every 30 seconds
setInterval(() => {
    if (token && document.getElementById('content').innerHTML.includes('Welcome')) {
        showDashboard();
    }
}, 30000);
