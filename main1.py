<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Professional Live IPL Mega Auction 2025</title>
    
    <style>
        :root {
            --bg-dark: #0f172a;
            --panel-bg: #1e293b;
            --border-color: #334155;
            --primary: #3b82f6;
            --accent: #f59e0b;
            --danger: #ef4444;
            --success: #10b981;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
        }
        
        body { font-family: 'Segoe UI', system-ui, sans-serif; background-color: var(--bg-dark); color: var(--text-main); margin: 0; padding: 0; min-height: 100vh; }
        header { background-color: #020617; border-bottom: 3px solid var(--accent); padding: 20px; text-align: center; box-shadow: 0 4px 20px rgba(0,0,0,0.5); }
        h1 { margin: 0; font-size: 2.5rem; letter-spacing: 2px; text-transform: uppercase; color: var(--text-main); }
        .subtitle { color: var(--accent); font-weight: bold; letter-spacing: 1px; margin-top: 5px; }

        .container { max-width: 1400px; margin: 20px auto; padding: 0 20px; }
        
        /* Setup Phase */
        .setup-instructions { background: rgba(245, 158, 11, 0.1); border: 1px solid var(--accent); color: var(--accent); padding: 15px; border-radius: 8px; text-align: center; font-size: 1.1rem; margin-bottom: 25px; }
        .teams-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 20px; }
        .team-card { background: var(--panel-bg); border: 1px solid var(--border-color); border-radius: 12px; padding: 20px; text-align: center; transition: transform 0.2s; }
        .team-card:hover { border-color: var(--primary); transform: translateY(-5px); }
        .team-logo { width: 75px; height: 75px; object-fit: contain; margin-bottom: 10px; filter: drop-shadow(0 4px 6px rgba(0,0,0,0.4)); }
        .purse-display { font-size: 1.3rem; font-weight: bold; color: var(--success); margin: 10px 0; }
        
        select, input { width: 100%; box-sizing: border-box; padding: 10px; margin-bottom: 10px; background: #0f172a; border: 1px solid var(--border-color); border-radius: 6px; color: white; font-size: 1rem; }
        button.action-btn { background: var(--primary); color: white; border: none; padding: 12px; width: 100%; border-radius: 6px; font-weight: bold; cursor: pointer; transition: 0.2s; text-transform: uppercase; }
        button.action-btn:hover { background: #2563eb; }
        button:disabled { background: var(--border-color) !important; color: #64748b !important; cursor: not-allowed; }
        
        .start-btn { background: var(--success); font-size: 1.5rem; padding: 20px; margin-top: 30px; letter-spacing: 1px; }
        .start-btn:hover { background: #059669; }
        
        .retained-list { margin-top: 15px; padding: 10px; background: rgba(0,0,0,0.3); border-radius: 6px; height: 90px; overflow-y: auto; text-align: left; font-size: 0.9rem; color: var(--text-muted); }

        /* Auction Phase Layout */
        #auction-phase { display: none; }
        .auction-layout { display: grid; grid-template-columns: 3fr 1fr; gap: 20px; }
        @media(max-width: 1100px) { .auction-layout { grid-template-columns: 1fr; } }
        
        /* Player Profile Card */
        .player-profile { background: var(--panel-bg); border: 1px solid var(--border-color); border-radius: 12px; padding: 30px; text-align: center; position: relative; display: flex; flex-direction: column; align-items: center; }
        .photo-wrapper { width: 160px; height: 160px; border-radius: 50%; padding: 4px; background: linear-gradient(135deg, var(--primary), var(--accent)); margin-bottom: 15px; }
        .player-photo { width: 100%; height: 100%; border-radius: 50%; object-fit: cover; background: #fff; }
        .player-name { font-size: 3rem; margin: 0; text-transform: uppercase; color: white; letter-spacing: 1px; }
        .player-role { font-size: 1.3rem; color: var(--accent); margin: 5px 0 20px 0; font-style: italic; }
        
        /* Live Bid Status Display */
        .bid-status-board { background: #020617; border: 2px solid var(--accent); border-radius: 12px; padding: 20px; width: 80%; display: flex; justify-content: space-between; align-items: center; margin-bottom: 30px; }
        .base-price-tag { background: #334155; padding: 10px 20px; border-radius: 30px; font-weight: bold; color: var(--text-main); }
        .current-bid-display { font-size: 3rem; font-weight: bold; color: var(--success); display: flex; align-items: center; gap: 15px; }
        .leader-logo { width: 50px; height: 50px; object-fit: contain; }

        /* Bidding Desks Area (The specific feature you asked for) */
        .bidding-arena-title { width: 100%; text-align: left; font-size: 1.2rem; color: var(--text-muted); border-bottom: 1px solid var(--border-color); padding-bottom: 10px; margin-bottom: 20px; text-transform: uppercase; }
        .bidding-desks { display: flex; flex-wrap: wrap; gap: 15px; justify-content: center; width: 100%; margin-bottom: 30px; }
        
        .bid-desk { background: rgba(0,0,0,0.4); border: 1px solid var(--border-color); border-radius: 10px; padding: 15px; width: 140px; text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: space-between; }
        .bid-desk.leading { border-color: var(--success); box-shadow: 0 0 15px rgba(16, 185, 129, 0.3); background: rgba(16, 185, 129, 0.1); }
        .bid-desk img { width: 50px; height: 50px; margin-bottom: 10px; }
        .desk-purse { font-size: 0.85rem; color: var(--text-muted); margin-bottom: 10px; }
        .bid-action-btn { background: var(--primary); color: white; border: none; padding: 10px; border-radius: 5px; width: 100%; cursor: pointer; font-weight: bold; transition: 0.2s; }
        .bid-action-btn:hover { background: #2563eb; transform: scale(1.05); }
        .bid-action-btn.leading-btn { background: var(--success); cursor: default; transform: none; }

        /* Master Controls */
        .master-controls { display: flex; gap: 20px; width: 100%; }
        .sell-btn { flex: 2; background: var(--success); font-size: 1.5rem; border: none; border-radius: 8px; color: white; cursor: pointer; font-weight: bold; text-transform: uppercase; transition: 0.2s; padding: 15px; }
        .sell-btn:hover:not(:disabled) { background: #059669; transform: translateY(-2px); }
        .unsold-btn { flex: 1; background: var(--danger); font-size: 1.2rem; border: none; border-radius: 8px; color: white; cursor: pointer; font-weight: bold; transition: 0.2s; padding: 15px; }
        .unsold-btn:hover { background: #dc2626; }

        /* Dashboard Sidebar */
        .dashboard { background: var(--panel-bg); border: 1px solid var(--border-color); border-radius: 12px; padding: 20px; height: fit-content; max-height: 85vh; overflow-y: auto; }
        .dash-header { border-bottom: 1px solid var(--border-color); padding-bottom: 10px; margin-top: 0; color: var(--accent); text-align: center; }
        .dash-team { display: flex; align-items: center; padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.05); }
        .dash-team img { width: 40px; height: 40px; margin-right: 15px; }
        .dash-info { flex-grow: 1; }
        .dash-name { margin: 0; font-weight: bold; font-size: 1.1rem; }
        .dash-purse { margin: 0; color: var(--success); font-weight: bold; }
        .dash-squad { margin: 0; font-size: 0.8rem; color: var(--text-muted); }
    </style>
</head>
<body>

    <header>
        <h1>Mega IPL Auction</h1>
        <div class="subtitle">Live Franchise Bidding System 2025</div>
    </header>

    <div class="container">
        <div id="setup-phase">
            <div class="setup-instructions">
                Pre-Auction: Select up to 4 core players per team. <br>
                <span style="font-size: 0.9rem; color: var(--text-muted);">(Cost: ₹5 Cr per player. Minimum 1 retention required to enter the auction room).</span>
            </div>
            <div class="teams-grid" id="setup-teams"></div>
            <button class="action-btn start-btn" onclick="startAuction()">LOCK SQUADS & OPEN BIDDING ARENA</button>
        </div>

        <div id="auction-phase">
            <div class="auction-layout">
                <div class="player-profile" id="player-card">
                    <div class="photo-wrapper">
                        <img id="p-img" class="player-photo" src="" alt="Player">
                    </div>
                    <h2 class="player-name" id="p-name">Player Name</h2>
                    <p class="player-role" id="p-role">Role</p>
                    
                    <div class="bid-status-board">
                        <div class="base-price-tag">Base: ₹<span id="p-base">0.00</span> Cr</div>
                        <div class="current-bid-display">
                            <span id="current-bid-text">NO BIDS</span>
                            <img id="leader-img" class="leader-logo" src="" style="display:none;" alt="Leader">
                        </div>
                    </div>

                    <div class="bidding-arena-title">Active Franchise Bidding Desks (Jumps by ₹0.20 Cr)</div>
                    <div class="bidding-desks" id="bidding-desks">
                        </div>

                    <div class="master-controls">
                        <button class="sell-btn" id="master-sell-btn" onclick="sellPlayer()" disabled>DROP HAMMER (SELL)</button>
                        <button class="unsold-btn" onclick="unsoldPlayer()">MARK UNSOLD</button>
                    </div>
                </div>
                
                <div class="dashboard">
                    <h2 class="dash-header">Live Purses</h2>
                    <div id="live-dashboard"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const teams = [
            { id: 'csk', name: 'CSK', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/2/2b/Chennai_Super_Kings_Logo.svg/220px-Chennai_Super_Kings_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['MS Dhoni', 'Ruturaj Gaikwad', 'Ravindra Jadeja', 'Shivam Dube', 'Matheesha Pathirana', 'Deepak Chahar', 'Ajinkya Rahane', 'Daryl Mitchell', 'Mustafizur Rahman', 'Tushar Deshpande', 'Rachin Ravindra'] },
            { id: 'mi', name: 'MI', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/c/cd/Mumbai_Indians_Logo.svg/220px-Mumbai_Indians_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['Rohit Sharma', 'Hardik Pandya', 'Jasprit Bumrah', 'Suryakumar Yadav', 'Ishan Kishan', 'Tilak Varma', 'Tim David', 'Gerald Coetzee', 'Piyush Chawla', 'Nehal Wadhera', 'Akash Madhwal'] },
            { id: 'rcb', name: 'RCB', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/2/2a/Royal_Challengers_Bengaluru_Logo.png/220px-Royal_Challengers_Bengaluru_Logo.png', purse: 60.0, squad: [], roster2024: ['Virat Kohli', 'Faf du Plessis', 'Glenn Maxwell', 'Rajat Patidar', 'Mohammed Siraj', 'Cameron Green', 'Dinesh Karthik', 'Will Jacks', 'Yash Dayal', 'Mahipal Lomror', 'Karn Sharma'] },
            { id: 'kkr', name: 'KKR', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/4/4c/Kolkata_Knight_Riders_Logo.svg/220px-Kolkata_Knight_Riders_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['Shreyas Iyer', 'Sunil Narine', 'Andre Russell', 'Varun Chakaravarthy', 'Rinku Singh', 'Mitchell Starc', 'Phil Salt', 'Venkatesh Iyer', 'Harshit Rana', 'Vaibhav Arora', 'Ramandeep Singh'] },
            { id: 'srh', name: 'SRH', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/8/81/Sunrisers_Hyderabad.svg/220px-Sunrisers_Hyderabad.svg.png', purse: 60.0, squad: [], roster2024: ['Pat Cummins', 'Travis Head', 'Abhishek Sharma', 'Heinrich Klaasen', 'Bhuvneshwar Kumar', 'T Natarajan', 'Nitish Kumar Reddy', 'Shahbaz Ahmed', 'Abdul Samad', 'Mayank Markande', 'Jaydev Unadkat'] },
            { id: 'dc', name: 'DC', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/f/f5/Delhi_Capitals_Logo.svg/220px-Delhi_Capitals_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['Rishabh Pant', 'David Warner', 'Axar Patel', 'Kuldeep Yadav', 'Tristan Stubbs', 'Jake Fraser-McGurk', 'Khaleel Ahmed', 'Mukesh Kumar', 'Ishant Sharma', 'Abishek Porel', 'Prithvi Shaw'] },
            { id: 'rr', name: 'RR', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/6/60/Rajasthan_Royals_Logo.svg/220px-Rajasthan_Royals_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['Sanju Samson', 'Jos Buttler', 'Yashasvi Jaiswal', 'Yuzvendra Chahal', 'Trent Boult', 'Riyan Parag', 'Ravichandran Ashwin', 'Sandeep Sharma', 'Avesh Khan', 'Dhruv Jurel', 'Shimron Hetmyer'] },
            { id: 'pbks', name: 'PBKS', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/d/d4/Punjab_Kings_Logo.svg/220px-Punjab_Kings_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['Shikhar Dhawan', 'Sam Curran', 'Kagiso Rabada', 'Arshdeep Singh', 'Liam Livingstone', 'Jonny Bairstow', 'Shashank Singh', 'Ashutosh Sharma', 'Harshal Patel', 'Prabhsimran Singh', 'Jitesh Sharma'] },
            { id: 'gt', name: 'GT', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/0/09/Gujarat_Titans_Logo.svg/220px-Gujarat_Titans_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['Shubman Gill', 'Rashid Khan', 'Sai Sudharsan', 'David Miller', 'Rahul Tewatia', 'Mohit Sharma', 'Noor Ahmad', 'Wriddhiman Saha', 'Umesh Yadav', 'Shahrukh Khan', 'Vijay Shankar'] },
            { id: 'lsg', name: 'LSG', logo: 'https://upload.wikimedia.org/wikipedia/en/thumb/a/a9/Lucknow_Super_Giants_IPL_Logo.svg/220px-Lucknow_Super_Giants_IPL_Logo.svg.png', purse: 60.0, squad: [], roster2024: ['KL Rahul', 'Quinton de Kock', 'Nicholas Pooran', 'Marcus Stoinis', 'Krunal Pandya', 'Ravi Bishnoi', 'Mohsin Khan', 'Mayank Yadav', 'Ayush Badoni', 'Naveen-ul-Haq', 'Deepak Hooda'] }
        ];

        let auctionPool = [];
        let currentPlayerIndex = 0;
        
        // Live Bidding State
        let currentLeaderId = null;
        let currentBidAmount = 0;

        // --- PHASE 1: SETUP ---
        function initSetup() {
            const grid = document.getElementById('setup-teams');
            teams.forEach(team => {
                let optionsHtml = <option value="">-- Select Player --</option>;
                team.roster2024.forEach(p => optionsHtml += <option value="${p}">${p}</option>);

                const div = document.createElement('div');
                div.className = 'team-card';
                div.innerHTML = `
                    <img src="${team.logo}" class="team-logo" alt="${team.name}">
                    <h3 style="margin:5px 0;">${team.name}</h3>
                    <div class="purse-display" id="purse-${team.id}">₹${team.purse.toFixed(2)} Cr</div>
                    <select id="select-${team.id}">${optionsHtml}</select>
                    <button class="action-btn" id="btn-${team.id}" onclick="retainPlayer('${team.id}')">Retain (₹5 Cr)</button>
                    <div class="retained-list" id="list-${team.id}"><strong>Retained (0/4):</strong><br></div>
                `;
                grid.appendChild(div);
            });
        }

        function retainPlayer(teamId) {
            const team = teams.find(t => t.id === teamId);
            const select = document.getElementById(select-${teamId});
            const pName = select.value;

            if (!pName) return alert("Select a player!");
            if (team.squad.length >= 4) return alert("Max 4 retentions.");
            if (team.squad.some(p => p.name === pName)) return alert("Already retained!");
            if (team.purse < 5) return alert("Not enough purse!");

            team.purse -= 5.0;
            team.squad.push({ name: pName, price: 5.0 });
            select.value = ""; 

            document.getElementById(purse-${teamId}).innerText = ₹${team.purse.toFixed(2)} Cr;
            document.getElementById(list-${teamId}).innerHTML = <strong>Retained (${team.squad.length}/4):</strong><br> + team.squad.map(p => ✔️ ${p.name}).join('<br>');

            if (team.squad.length >= 4) {
                select.disabled = true;
                document.getElementById(btn-${teamId}).disabled = true;
                document.getElementById(btn-${teamId}).innerText = "Max Reached";
            }
        }

        function startAuction() {
            const eligible = teams.filter(t => t.squad.length >= 1);
            if (eligible.length < 2) return alert("At least 2 teams must retain players to open the auction!");
            
            generateAuctionPool();
            document.getElementById('setup-phase').style.display = 'none';
            document.getElementById('auction-phase').style.display = 'block';
            
            updateDashboard();
            loadPlayer();
        }

        function generateAuctionPool() {
            teams.forEach(t => {
                t.roster2024.forEach(pName => {
                    if (!t.squad.some(p => p.name === pName)) {
                        let base = 0.75; 
                        if (['Mitchell Starc', 'Rishabh Pant', 'Shreyas Iyer', 'KL Rahul', 'Mohammed Siraj', 'Kagiso Rabada', 'Arshdeep Singh', 'Yuzvendra Chahal'].includes(pName)) base = 2.0;
                        else if (['Phil Salt', 'David Miller', 'Ajinkya Rahane', 'Sam Curran', 'Marcus Stoinis'].includes(pName)) base = 1.5;
                        else if (['Ashutosh Sharma', 'Shashank Singh', 'Nehal Wadhera', 'Mayank Yadav', 'Abishek Porel'].includes(pName)) base = 0.30; 
                        
                        auctionPool.push({ name: pName, role: '2025 Pool', base: base, img: https://ui-avatars.com/api/?name=${encodeURIComponent(pName)}&background=random&color=fff&size=160&bold=true });
                    }
                });
            });
            // New Debuts
            auctionPool.push({ name: 'James Anderson', role: 'Bowler', base: 1.25, img: https://ui-avatars.com/api/?name=James+Anderson&background=random&color=fff&size=160&bold=true });
            auctionPool.push({ name: 'Thomas Draca', role: 'Bowler', base: 0.30, img: https://ui-avatars.com/api/?name=Thomas+Draca&background=random&color=fff&size=160&bold=true });
            auctionPool.sort(() => Math.random() - 0.5);
        }

        // --- PHASE 2: LIVE ENGINE ---
        function updateDashboard() {
            const dash = document.getElementById('live-dashboard');
            dash.innerHTML = '';
            teams.forEach(t => {
                const disqualified = t.squad.length === 0;
                dash.innerHTML += `
                    <div class="dash-team" style="opacity: ${disqualified ? '0.3' : '1'};">
                        <img src="${t.logo}" alt="${t.name}">
                        <div class="dash-info">
                            <p class="dash-name">${t.name} ${disqualified ? '<span style="color:red;font-size:0.8rem;">(OUT)</span>' : ''}</p>
                            <p class="dash-squad">Squad: ${t.squad.length}</p>
                        </div>
                        <p class="dash-purse">₹${t.purse.toFixed(2)}</p>
                    </div>
                `;
            });
        }

        function loadPlayer() {
            if (currentPlayerIndex >= auctionPool.length) {
                document.getElementById('player-card').innerHTML = <h2 class="player-name">AUCTION OVER</h2><p>All players sold.</p>;
                return;
            }
            const p = auctionPool[currentPlayerIndex];
            document.getElementById('p-name').innerText = p.name;
            document.getElementById('p-role').innerText = p.role;
            document.getElementById('p-base').innerText = p.base.toFixed(2);
            document.getElementById('p-img').src = p.img;
            
            // Reset Bidding State
            currentLeaderId = null;
            currentBidAmount = p.base;
            
            updateBidDisplayBoard();
            renderBiddingDesks();
        }

        function updateBidDisplayBoard() {
            const textEl = document.getElementById('current-bid-text');
            const imgEl = document.getElementById('leader-img');
            const sellBtn = document.getElementById('master-sell-btn');

            if (!currentLeaderId) {
                textEl.innerText = "WAITING FOR BIDS";
                textEl.style.color = "var(--text-muted)";
                imgEl.style.display = "none";
                sellBtn.disabled = true;
                sellBtn.innerText = "DROP HAMMER (SELL)";
            } else {
                const leaderTeam = teams.find(t => t.id === currentLeaderId);
                textEl.innerText = ₹${currentBidAmount.toFixed(2)} Cr;
                textEl.style.color = "var(--success)";
                imgEl.src = leaderTeam.logo;
                imgEl.style.display = "block";
                sellBtn.disabled = false;
                sellBtn.innerText = SELL TO ${leaderTeam.name} (₹${currentBidAmount.toFixed(2)} Cr);
            }
        }

        function renderBiddingDesks() {
            const deskContainer = document.getElementById('bidding-desks');
            deskContainer.innerHTML = '';
            
            // Only teams that retained >= 1 player are in the auction room
            const eligibleTeams = teams.filter(t => t.squad.length >= 1);
            
            eligibleTeams.forEach(team => {
                const isLeader = (currentLeaderId === team.id);
                // The amount required to place the NEXT bid
                const requiredToBid = currentLeaderId === null ? currentBidAmount : currentBidAmount + 0.20;
                const canAfford = team.purse >= requiredToBid;

                const desk = document.createElement('div');
                desk.className = bid-desk ${isLeader ? 'leading' : ''};
                
                let btnHtml = '';
                if (isLeader) {
                    btnHtml = <button class="bid-action-btn leading-btn" disabled>LEADING</button>;
                } else if (!canAfford) {
                    btnHtml = <button class="bid-action-btn" disabled>NO FUNDS</button>;
                } else {
                    btnHtml = <button class="bid-action-btn" onclick="placeBid('${team.id}')">Bid ₹${requiredToBid.toFixed(2)}</button>;
                }

                desk.innerHTML = `
                    <img src="${team.logo}" alt="${team.name}">
                    <div class="desk-purse">Purse: ₹${team.purse.toFixed(2)}</div>
                    ${btnHtml}
                `;
                deskContainer.appendChild(desk);
            });
        }

        function placeBid(teamId) {
            // First bid sets to base price. Subsequent bids add 0.20
            if (currentLeaderId !== null) {
                currentBidAmount = Math.round((currentBidAmount + 0.20) * 100) / 100; // avoid floating point issues
            }
            currentLeaderId = teamId;
            
            updateBidDisplayBoard();
            renderBiddingDesks();
        }

        function sellPlayer() {
            if (!currentLeaderId) return; // Protected by disabled button anyway
            
            const player = auctionPool[currentPlayerIndex];
            const team = teams.find(t => t.id === currentLeaderId);

            // Process Sale
            team.purse -= currentBidAmount;
            team.squad.push({ name: player.name, price: currentBidAmount });
            
            alert(🔨 SOLD! ${player.name} goes to ${team.name} for ₹${currentBidAmount.toFixed(2)} Crores!);
            
            currentPlayerIndex++;
            updateDashboard();
            loadPlayer();
        }

        function unsoldPlayer() {
            const player = auctionPool[currentPlayerIndex];
            alert(❌ UNSOLD! No final bids for ${player.name}.);
            currentPlayerIndex++;
            loadPlayer();
        }

        window.onload = initSetup;
    </script>
</body>
</html>