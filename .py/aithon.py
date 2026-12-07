<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CampusConnect - Smart Campus Platform</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }

        .navbar {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 20px rgba(0,0,0,0.1);
            position: fixed;
            width: 100%;
            top: 0;
            z-index: 1000;
        }

        .logo {
            font-size: 1.5rem;
            font-weight: bold;
            color: #667eea;
        }

        .nav-links {
            display: flex;
            gap: 2rem;
        }

        .nav-links a {
            text-decoration: none;
            color: #333;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            transition: all 0.3s ease;
        }

        .nav-links a:hover, .nav-links a.active {
            background: #667eea;
            color: white;
        }

        .container {
            max-width: 1200px;
            margin: 100px auto 0;
            padding: 2rem;
            display: grid;
            grid-template-columns: 1fr 2fr 1fr;
            gap: 2rem;
        }

        .sidebar-left, .sidebar-right {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 1.5rem;
            height: fit-content;
        }

        .main-content {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 2rem;
        }

        .section {
            display: none;
        }

        .section.active {
            display: block;
        }

        .chat-container {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 1rem;
            margin-bottom: 2rem;
        }

        .chat-messages {
            height: 300px;
            overflow-y: auto;
            padding: 1rem;
            background: white;
            border-radius: 8px;
            margin-bottom: 1rem;
        }

        .message {
            margin-bottom: 1rem;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            max-width: 80%;
        }

        .message.bot {
            background: #667eea;
            color: white;
        }

        .message.user {
            background: #e9ecef;
            margin-left: auto;
        }

        .chat-input {
            display: flex;
            gap: 1rem;
        }

        .chat-input input {
            flex: 1;
            padding: 0.8rem;
            border: 1px solid #ddd;
            border-radius: 25px;
            outline: none;
        }

        .btn {
            background: #667eea;
            color: white;
            border: none;
            padding: 0.8rem 1.5rem;
            border-radius: 25px;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .btn:hover {
            background: #5a6fd8;
            transform: translateY(-2px);
        }

        .voice-btn {
            background: #dc3545;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .voice-btn.listening {
            animation: pulse 1s infinite;
        }

        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); }
        }

        .feature-card {
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }

        .feature-card:hover {
            transform: translateY(-5px);
        }

        .emergency-alert {
            background: #ff4757;
            color: white;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            text-align: center;
            display: none;
        }

        .emergency-alert.active {
            display: block;
            animation: flashAlert 2s infinite;
        }

        @keyframes flashAlert {
            0%, 50% { opacity: 1; }
            25%, 75% { opacity: 0.5; }
        }

        .friends-list {
            max-height: 400px;
            overflow-y: auto;
        }

        .friend-card {
            display: flex;
            align-items: center;
            gap: 1rem;
            padding: 0.8rem;
            border-bottom: 1px solid #eee;
        }

        .profile-pic {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: #667eea;
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
        }

        .status-online {
            width: 10px;
            height: 10px;
            background: #2ed573;
            border-radius: 50%;
            position: absolute;
            margin-top: -30px;
            margin-left: 30px;
        }

        .quick-actions {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem;
            margin-bottom: 2rem;
        }

        .action-btn {
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            padding: 1rem;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
        }

        .action-btn:hover {
            background: #667eea;
            color: white;
        }

        .language-selector {
            margin-bottom: 1rem;
        }

        .language-selector select {
            width: 100%;
            padding: 0.5rem;
            border-radius: 5px;
            border: 1px solid #ddd;
        }

        // Enhanced Instagram-like functions
        let selectedPostType = '';

        function selectPostType(element) {
            // Remove active class from all post types
            document.querySelectorAll('.post-type').forEach(el => el.classList.remove('active'));
            // Add active class to selected
            element.classList.add('active');
            selectedPostType = element.getAttribute('data-type');
        }

        function createPost() {
            const caption = document.getElementById('postCaption').value;
            if (!caption.trim()) {
                addMessage('⚠️ Please add a caption to your post!', 'bot');
                return;
            }
            
            addMessage(`🎉 Post created successfully! Your ${selectedPostType || 'campus life'} post is now live on MRDU feed! 📱 Your friends will see it in their timeline and stories.`, 'bot');
            document.getElementById('postCaption').value = '';
            
            // Simulate adding the post to the feed
            setTimeout(() => {
                addMessage(`📈 Your post is gaining traction! 15 likes and 5 comments in just 2 minutes! 🔥`, 'bot');
            }, 3000);
        }

        function likePost(element) {
            if (element.classList.contains('liked')) {
                element.innerHTML = '🤍';
                element.classList.remove('liked');
            } else {
                element.innerHTML = '❤️';
                element.classList.add('liked');
                // Heart animation
                element.style.transform = 'scale(1.3)';
                setTimeout(() => {
                    element.style.transform = 'scale(1)';
                }, 200);
            }
        }

        function commentPost() {
            addMessage('💬 Comment section opened! Write your thoughts about this MRDU post.', 'bot');
        }

        function sharePost() {
            addMessage('📤 Post shared to your MRDU story! Your friends can now see this in your story highlights.', 'bot');
        }

        function viewStory(name) {
            if (name === 'Your Story') {
                addMessage('📱 Create your MRDU story! Share what\'s happening in your campus life right now - study sessions, events, achievements!', 'bot');
            } else if (name === 'MRDU Official') {
                addMessage('🎓 MRDU Official Story: New semester registration open, TechFest updates, placement drives, and important announcements!', 'bot');
            } else {
                addMessage(`👀 Viewing ${name}'s story: Recent campus activities, study sessions, and fun moments with friends!`, 'bot');
            }
        }

        function addLocation() {
            const locations = [
                '📍 MRDU Library',
                '📍 MRDU Main Canteen', 
                '📍 MRDU Block A',
                '📍 MRDU Auditorium',
                '📍 MRDU Sports Ground',
                '📍 MRDU Hostel',
                '📍 MRDU Lab Complex'
            ];
            const randomLocation = locations[Math.floor(Math.random() * locations.length)];
            addMessage(`📍 Location added: ${randomLocation}. Your friends will know where you are!`, 'bot');
        }

        function addHashtag(element) {
            const captionInput = document.getElementById('postCaption');
            if (captionInput) {
                captionInput.value += ' ' + element.textContent;
                captionInput.focus();
            }
        }

        // Enhanced existing functions
        function sharePhoto() {
            addMessage(`🎉 Photo shared to MRDU Instagram feed! Your campus moment is now live with smart captions and location tags. Watch the likes pour in! 📸✨`, 'bot');
        }

        function uploadPhoto() {
            addMessage(`📸 Photo upload ready! Choose from: 📱 Camera, 🖼️ Gallery, or 📹 Video. Add filters, captions, and tags to make your MRDU post shine!`, 'bot');
        }

        @media (max-width: 768px) {
            .container {
                grid-template-columns: 1fr;
                margin-top: 80px;
                padding: 1rem;
            }
            
            .navbar {
                padding: 1rem;
                flex-direction: column;
                gap: 1rem;
            }
            
            .post-image {
                height: 300px;
            }
            
            .post-type {
                font-size: 0.8rem;
                padding: 0.4rem 0.8rem;
            }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="logo">🎓 CampusConnect</div>
        <div class="nav-links">
            <a href="#" onclick="showSection('dashboard')" class="active">Dashboard</a>
            <a href="#" onclick="showSection('navigator')">Navigator</a>
            <a href="#" onclick="showSection('social')">Social</a>
            <a href="#" onclick="showSection('assignments')">Assignments</a>
            <a href="#" onclick="showSection('emergency')">Emergency</a>
        </div>
    </nav>

    <div class="container">
        <!-- Left Sidebar -->
        <div class="sidebar-left">
            <div class="language-selector">
                <select id="languageSelect" onchange="changeLanguage()">
                    <option value="en">English</option>
                    <option value="hi">हिंदी</option>
                    <option value="te">తెలుగు</option>
                    <option value="ta">தமிழ்</option>
                </select>
            </div>

            <div class="emergency-alert" id="emergencyAlert">
                🚨 EMERGENCY ALERT: Campus lockdown in effect. Stay in secure locations.
            </div>

            <div class="quick-actions">
                <div class="action-btn" onclick="findNearestWifi()">📶 Find WiFi</div>
                <div class="action-btn" onclick="findStudyBuddy()">👥 Study Buddy</div>
                <div class="action-btn" onclick="checkAssignments()">📚 Assignments</div>
                <div class="action-btn" onclick="campusMap()">🗺️ Campus Map</div>
            </div>

            <div class="feature-card">
                <h3>🔔 Notifications</h3>
                <div id="notifications">
                    <p>📅 Assignment due tomorrow: AI Project</p>
                    <p>🎉 Hackathon registration open</p>
                    <p>📍 Library closes at 9 PM today</p>
                </div>
            </div>
        </div>

        <!-- Main Content -->
        <div class="main-content">
            <!-- Dashboard Section -->
            <div id="dashboard" class="section active">
                <h1>Welcome to CampusConnect! 👋</h1>
                
                <div class="chat-container">
                    <h3>🤖 Campus Assistant</h3>
                    <div class="chat-messages" id="chatMessages">
                        <div class="message bot">
                            Hi! I'm your Smart Campus Assistant. Ask me anything about campus life, directions, schedules, or connect with friends!
                        </div>
                    </div>
                    <div class="chat-input">
                        <input type="text" id="chatInput" placeholder="Ask me anything..." onkeypress="handleEnter(event)">
                        <button class="btn" onclick="sendMessage()">Send</button>
                        <button class="voice-btn" id="voiceBtn" onclick="toggleVoice()">🎤</button>
                    </div>
                </div>

                <div class="feature-card">
                    <h3>📊 Today's Overview</h3>
                    <p><strong>Next Class:</strong> AI & ML - Room 301 (2:00 PM)</p>
                    <p><strong>Assignments Due:</strong> 2 pending</p>
                    <p><strong>Friends Online:</strong> 12 active</p>
                    <p><strong>Campus Events:</strong> Tech Talk at 5 PM</p>
                </div>
            </div>

            <!-- Navigator Section -->
            <div id="navigator" class="section">
                <h2>🧭 Intelligent Campus Navigator</h2>
                
                <div class="feature-card">
                    <h3>🗺️ Interactive Campus Map</h3>
                    <div style="background: #f0f0f0; height: 300px; border-radius: 10px; display: flex; align-items: center; justify-content: center; margin: 1rem 0;">
                        <p>Interactive campus map will load here<br>📍 Current Location: Library<br>📶 WiFi Strength: Strong (4/5)</p>
                    </div>
                    
                    <div class="quick-actions">
                        <div class="action-btn" onclick="findLocation('library')">📚 Library</div>
                        <div class="action-btn" onclick="findLocation('cafeteria')">🍽️ Cafeteria</div>
                        <div class="action-btn" onclick="findLocation('parking')">🚗 Parking</div>
                        <div class="action-btn" onclick="findLocation('wifi')">📶 Best WiFi</div>
                    </div>
                </div>

                <div class="feature-card">
                    <h3>📍 Quick Navigation</h3>
                    <input type="text" placeholder="Where do you want to go?" style="width: 100%; padding: 0.8rem; border-radius: 5px; border: 1px solid #ddd; margin-bottom: 1rem;">
                    <button class="btn" onclick="navigate()">Get Directions</button>
                </div>
            </div>

            <!-- Social Section -->
            <div id="social" class="section">
                <h2>👥 Campus Social Network</h2>
                
                <div class="feature-card">
                    <h3>✍️ Share Your Ideas</h3>
                    <textarea placeholder="What's on your mind? Share your project ideas, thoughts, or ask for collaboration..." style="width: 100%; height: 100px; padding: 1rem; border-radius: 5px; border: 1px solid #ddd; margin-bottom: 1rem; resize: vertical;"></textarea>
                    <button class="btn" onclick="shareIdea()">Share Idea</button>
                </div>

                <div class="feature-card">
                    <h3>🎯 Find Study Partners</h3>
                    <input type="text" placeholder="Enter course name (e.g., AI, Data Structures)" style="width: 70%; padding: 0.8rem; border-radius: 5px; border: 1px solid #ddd; margin-right: 1rem;">
                    <button class="btn" onclick="findStudyGroup()">Find Group</button>
                    
                    <div style="margin-top: 1rem;">
                        <h4>📚 Active Study Groups:</h4>
                        <div class="friend-card">
                            <div class="profile-pic">AI</div>
                            <div>
                                <strong>AI Study Group</strong><br>
                                <small>5 members • Meeting today 6 PM</small>
                            </div>
                            <button class="btn" style="margin-left: auto; padding: 0.5rem 1rem;">Join</button>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Assignments Section -->
            <div id="assignments" class="section">
                <h2>📚 Assignment Tracker</h2>
                
                <div class="feature-card">
                    <h3>📋 Pending Assignments</h3>
                    <div id="assignmentsList">
                        <div style="border-left: 4px solid #ff4757; padding-left: 1rem; margin-bottom: 1rem;">
                            <strong>AI Project Report</strong> - Due: Tomorrow<br>
                            <small>Course: Artificial Intelligence | HOD: Dr. Smith</small>
                            <br><button class="btn" style="margin-top: 0.5rem; padding: 0.3rem 1rem;">Contact HOD</button>
                        </div>
                        <div style="border-left: 4px solid #ffa502; padding-left: 1rem; margin-bottom: 1rem;">
                            <strong>Database Design</strong> - Due: 3 days<br>
                            <small>Course: DBMS | HOD: Prof. Johnson</small>
                            <br><button class="btn" style="margin-top: 0.5rem; padding: 0.3rem 1rem;">Contact HOD</button>
                        </div>
                    </div>
                </div>

                <div class="feature-card">
                    <h3>➕ Add New Assignment</h3>
                    <input type="text" placeholder="Assignment Title" style="width: 100%; padding: 0.8rem; border-radius: 5px; border: 1px solid #ddd; margin-bottom: 1rem;">
                    <input type="date" style="width: 100%; padding: 0.8rem; border-radius: 5px; border: 1px solid #ddd; margin-bottom: 1rem;">
                    <button class="btn" onclick="addAssignment()">Add Assignment</button>
                </div>
            </div>

            <!-- Emergency Section -->
            <div id="emergency" class="section">
                <h2>🚨 Emergency & Safety</h2>
                
                <div class="feature-card">
                    <h3>📞 Emergency Contacts</h3>
                    <div class="quick-actions">
                        <div class="action-btn" onclick="callEmergency('security')" style="background: #ff4757; color: white;">🚔 Campus Security</div>
                        <div class="action-btn" onclick="callEmergency('medical')" style="background: #2ed573; color: white;">🏥 Medical Center</div>
                        <div class="action-btn" onclick="callEmergency('fire')" style="background: #ffa502; color: white;">🔥 Fire Department</div>
                        <div class="action-btn" onclick="callEmergency('counseling')" style="background: #5352ed; color: white;">🧠 Counseling</div>
                    </div>
                </div>

                <div class="feature-card">
                    <h3>📍 Safety Features</h3>
                    <button class="btn" onclick="requestSafetyEscort()" style="width: 100%; margin-bottom: 1rem;">Request Safety Escort</button>
                    <button class="btn" onclick="reportIncident()" style="width: 100%; margin-bottom: 1rem; background: #ffa502;">Report Incident</button>
                    <button class="btn" onclick="sendMassAlert()" style="width: 100%; background: #ff4757;">Send Emergency Alert</button>
                </div>
            </div>
        </div>

        <!-- Right Sidebar -->
        <div class="sidebar-right">
            <div class="feature-card">
                <h3