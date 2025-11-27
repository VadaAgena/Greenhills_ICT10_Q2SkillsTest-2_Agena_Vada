from pyscript import display

# Dictionary containing club information
clubs = {
    "art": {
        "name": "Art Club",
        "description": "A creative space for students to explore various art forms including painting, drawing, crafts, and digital art. We encourage self-expression and artistic development.",
        "meeting_time": "Every Tuesday, 2:00 PM - 4:00 PM",
        "moderator": "Ms. Suarez",
        "members": 20,
        "icon": "fas fa-palette"
    },
    "communication": {
        "name": "Communication Arts Club",
        "description": "Focuses on developing public speaking, debate, and interpersonal communication skills. Perfect for students interested in journalism, broadcasting, or leadership roles.",
        "meeting_time": "Every Tuesday, 3:00 PM - 4:30 PM",
        "moderator": "Sir Loreto",
        "members": 18,
        "icon": "fas fa-bullhorn"
    },
    "volleyball": {
        "name": "Volleyball Club",
        "description": "Open to all skill levels! We practice volleyball techniques, play friendly matches, and promote physical fitness and teamwork in a fun environment.",
        "meeting_time": "Mondays and Thursdays, 3:00 PM - 5:00 PM",
        "moderator": "Sir Gervacio",
        "members": 32,
        "icon": "fas fa-volleyball"
    },
    "glee": {
        "name": "Glee Club",
        "description": "A vibrant singing group that performs various musical genres. We welcome all voices and focus on harmony, performance skills, and musical enjoyment.",
        "meeting_time": "Every Thursday, 2:00 PM - 3:00 PM",
        "moderator": "Sir Guzman",
        "members": 28,
        "icon": "fas fa-music"
    },
    "dance": {
        "name": "Dance Club",
        "description": "Move your body to the beat! Feel the rhythm! Students get to explore different dancing styles, cultural varieties, and stay active! Any student wishing to exercise and have fun at the same time is welcome.",
        "meeting_time": "Every Mondays and Thursdays, 3:00 PM - 5:00 PM",
        "moderator": "Ms. Estanislao",
        "members": 15,
        "icon": "fas fa-disco-ball"
    },
    "band": {
        "name": "Band Club",
        "description": "Make your own music with an instrument of your own, alongside your fellow bandmates!  Come join us with any instrument you own, or choose one in the club itself and play along to the melody!",
        "meeting_time": "Every Tuesday, 7:00 AM - 8:00 AM",
        "moderator": "Sir Al and Sir Circico",
        "members": 19,
        "icon": "fas fa-guitar"
    }
}

def display_club_info(club_key):
    """Display information for the selected club"""
    if club_key in clubs:
        club = clubs[club_key]
        
        # Create HTML content for display
        html_content = f"""
        <div class="club-info">
            <h3>🎨 {club['name']}</h3>
            <p><span class="info-label">Description:</span> {club['description']}</p>
            <p><span class="info-label">Meeting Time:</span> {club['meeting_time']}</p>
            <p><span class="info-label">Location:</span> {club['location']}</p>
            <p><span class="info-label">Club Moderator:</span> {club['moderator']}</p>
            <p><span class="info-label">Number of Members:</span> {club['members']}</p>
        </div>
        """
        display(html_content, target="clubInfo")
    else:
        display("", target="clubInfo")

def display_all_clubs():
    """Display information for all clubs"""
    all_clubs_html = "<h2>All School Clubs Information</h2>"
    
    for club_key, club in clubs.items():
        all_clubs_html += f"""
        <div class="club-info" style="margin-bottom: 20px;">
            <h3>🎨 {club['name']}</h3>
            <p><span class="info-label">Description:</span> {club['description']}</p>
            <p><span class="info-label">Meeting Time:</span> {club['meeting_time']}</p>
            <p><span class="info-label">Location:</span> {club['location']}</p>
            <p><span class="info-label">Club Moderator:</span> {club['moderator']}</p>
            <p><span class="info-label">Number of Members:</span> {club['members']}</p>
        </div>
        """
    
    display(all_clubs_html, target="clubInfo")

# Set up event listener for dropdown
def setup_event_listener():
    from js import document
    
    def on_club_change(event):
        selected_club = document.getElementById("clubSelect").value
        if selected_club:
            display_club_info(selected_club)
        else:
            display("", target="clubInfo")
    
    # Add event listener to dropdown
    dropdown = document.getElementById("clubSelect")
    dropdown.addEventListener("change", on_club_change)

# Initialize by displaying all clubs when the page loads
display_all_clubs()
setup_event_listener()