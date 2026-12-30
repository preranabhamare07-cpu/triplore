import html
from pathlib import Path

import streamlit as st


# Paths relative to this file so the app works from any working directory
FRONTEND_DIR = Path(__file__).parent
STYLES_PATH = FRONTEND_DIR / "styles.css"


# Travel form options
TRAVEL_MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

ALL_INTERESTS = [
    "Beaches",
    "Adventure",
    "Nature",
    "History",
    "Food",
    "Shopping",
]

# Short month labels and general calendar seasons (not live weather data)
MONTH_SEASONS = {
    "January": "Winter",
    "February": "Winter",
    "March": "Spring",
    "April": "Spring",
    "May": "Spring",
    "June": "Summer",
    "July": "Summer",
    "August": "Summer",
    "September": "Autumn",
    "October": "Autumn",
    "November": "Autumn",
    "December": "Winter",
}

# Quick destination chips under the search bar
SUGGESTION_CHIPS = ["Goa", "Bali", "Manali", "Kyoto"]

# One-tap traveller group presets
TRAVELLER_PRESETS = [
    ("Solo", 1),
    ("Couple", 2),
    ("Family (4)", 4),
    ("Group (6)", 6),
]

# Quick circular photo categories shown under the search bar
QUICK_CATEGORIES = [
    {
        "label": "Beaches",
        "image": "cat_beaches.jpg",
        "alt": "Sunny turquoise beach and coastal cliffs under bright clouds",
    },
    {
        "label": "Food",
        "image": "cat_food.jpg",
        "alt": "Traditional feast served on a fresh green banana leaf",
    },
    {
        "label": "Adventure",
        "image": "cat_adventure.jpg",
        "alt": "Travelers with backpacks watching sunset over a scenic valley",
    },
    {
        "label": "History",
        "image": "cat_history.jpg",
        "alt": "Taj Mahal reflected in a calm pool at golden sunset",
    },
]

# Curated editorial destination cards (no fake prices or fake live weather)
POPULAR_DESTINATIONS = [
    {
        "name": "Bali",
        "subtitle": "Indonesia",
        "badge": "Island escape",
        "image": "dest_bali.jpg",
        "alt": "Ulun Danu Beratan pagoda temple on a calm misty lake in Bali",
        "interests": ["Beaches", "Nature", "History", "Food"],
    },
    {
        "name": "Maldives",
        "subtitle": "Tropical atolls",
        "badge": "Clear lagoons",
        "image": "dest_maldives.jpg",
        "alt": "Wooden overwater bungalows stretching into a turquoise Maldives lagoon",
        "interests": ["Beaches", "Nature", "Food"],
    },
    {
        "name": "Switzerland",
        "subtitle": "Alpine beauty",
        "badge": "Mountain peaks",
        "image": "dest_switzerland.jpg",
        "alt": "Snow-capped Swiss Alps reflected in a calm deep teal lake with chalets",
        "interests": ["Adventure", "Nature", "Shopping"],
    },
]

ROADMAP_PHASES = [
    ("Phase 1", "Folder structure, theme, requirements & interactive Streamlit UI", True),
    ("Phase 2", "FastAPI backend with GET /health endpoint", False),
    ("Phase 3", "Destination geocoding via Open-Meteo Geocoding API", False),
    ("Phase 4", "Live weather & forecast via Open-Meteo Weather API", False),
    ("Phase 5", "Nearby attractions via OpenStreetMap Overpass API", False),
    ("Phase 6", "Connect Streamlit frontend to FastAPI with HTTP GET requests", False),
    ("Phase 7", "Test destinations, empty responses & error handling", False),
]


def image_url(filename: str) -> str:
    """Return the Streamlit static URL for an optimized image in frontend/static/images."""
    return f"app/static/images/{filename}"


def init_session_state() -> None:
    """Initialize app state once per user session."""
    defaults = {
        "active_nav": "Home",
        "destination_query": "",
        "submitted_destination": "",
        "travellers": 2,
        "travel_month": "December",
        "selected_interests": ["Beaches", "Nature"],
        "wishlist": [],
        "card_3d_mode": "Perspective tilt",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def toggle_interest(interest: str) -> None:
    """Add or remove a travel interest from session state."""
    current = list(st.session_state["selected_interests"])
    if interest in current:
        current.remove(interest)
    else:
        current.append(interest)
    st.session_state["selected_interests"] = current


def toggle_wishlist(name: str) -> None:
    """Save or remove a destination from the session wishlist."""
    wishlist = list(st.session_state["wishlist"])
    if name in wishlist:
        wishlist.remove(name)
    else:
        wishlist.append(name)
    st.session_state["wishlist"] = wishlist


def select_destination(name: str, navigate_home: bool = True) -> None:
    """Select a destination and open its trip summary with subtle feedback."""
    st.session_state["destination_query"] = name
    st.session_state["submitted_destination"] = name
    if navigate_home:
        st.session_state["active_nav"] = "Home"
    st.toast(f"Opened trip preview for {name}", icon=":material/travel_explore:")


def clear_destination() -> None:
    """Return cleanly from trip summary back to the discovery state."""
    st.session_state["submitted_destination"] = ""
    st.toast("Returned to destination discovery", icon=":material/explore:")


def change_travellers(delta: int) -> None:
    """Step traveller count up or down while keeping it between 1 and 20."""
    updated = st.session_state["travellers"] + delta
    st.session_state["travellers"] = max(1, min(20, updated))


def set_travellers(count: int) -> None:
    """Set traveller count from a quick preset button."""
    st.session_state["travellers"] = count


def set_travel_month(month: str) -> None:
    """Update the preferred travel month."""
    st.session_state["travel_month"] = month


def set_nav(tab_name: str) -> None:
    """Switch the active page view from the bottom navigation bar."""
    st.session_state["active_nav"] = tab_name


def render_outer_video_backdrop() -> None:
    """Render the softly blurred background YouTube video (0:05 to 1:05) behind the dashboard."""
    with st.container(key="outer_video_bg"):
        st.iframe(
            "/app/static/video_bg.html?mode=backdrop&v=3",
            height=900,
            tab_index=-1,
            alt="Ambient blurred travel video backdrop",
        )


def render_hero() -> None:
    """Render the hero content floating cleanly over the looping input-box video."""
    st.html(
        """
        <section class="triplore-hero">
            <div class="triplore-topbar">
                <div class="triplore-brand">
                    <span class="triplore-brand-mark">&#9992;</span>
                    <span>Triplore</span>
                </div>
                <div class="triplore-phase-pill">
                    <span class="triplore-dot"></span>
                    <span>Phase 1 &middot; UI Preview</span>
                </div>
            </div>
            <div class="triplore-hero-content">
                <p class="triplore-script">Explore the world</p>
                <h1 class="triplore-headline">
                    Discover.<br/>
                    Travel.<br/>
                    <span class="accent">Remember.</span>
                </h1>
                <p class="triplore-sub">
                    Unforgettable journeys, crafted just for you.
                </p>
            </div>
            <div class="triplore-hero-3d-badge">
                <div class="badge-label">Live data coming soon</div>
                <div class="badge-value">FastAPI + Open-Meteo</div>
            </div>
        </section>
        """
    )


def render_search_pill() -> None:
    """Render the floating white pill search bar plus clickable suggestion chips."""
    with st.container(key="hero_search_wrap"):
        with st.container(key="hero_search_form"):
            with st.form("pill_search_form", border=False):
                col_input, col_btn = st.columns([4.2, 1.1], vertical_alignment="center")
                with col_input:
                    query = st.text_input(
                        "Search destination",
                        value=st.session_state["destination_query"],
                        placeholder="Search destinations, e.g. Goa, Kyoto, Bali...",
                        label_visibility="collapsed",
                    )
                with col_btn:
                    submitted = st.form_submit_button(
                        "Search",
                        type="primary",
                        icon=":material/search:",
                        width="stretch",
                    )

            if submitted:
                cleaned = query.strip()
                st.session_state["destination_query"] = cleaned
                if not cleaned:
                    st.warning(
                        "Please type a destination name before searching.",
                        title="Destination required",
                        icon=":material/warning:",
                    )
                else:
                    st.session_state["submitted_destination"] = cleaned
                    st.session_state["active_nav"] = "Home"
                    st.toast(
                        f"Trip preview ready for {cleaned}!",
                        icon=":material/check_circle:",
                    )

        # Clickable suggestion chips right below the search pill
        active_dest = st.session_state["submitted_destination"].lower()
        with st.container(key="suggestion_chips_row"):
            chip_cols = st.columns([0.9, 1, 1, 1, 1], vertical_alignment="center")
            with chip_cols[0]:
                st.html('<div class="triplore-chips-label">Try:</div>')
            for col, place in zip(chip_cols[1:], SUGGESTION_CHIPS):
                is_selected = place.lower() == active_dest
                with col:
                    st.button(
                        place,
                        key=f"chip_{place}",
                        type="primary" if is_selected else "secondary",
                        icon=":material/location_on:" if is_selected else ":material/north_east:",
                        on_click=select_destination,
                        args=(place,),
                        width="stretch",
                    )


def render_category_bar() -> None:
    """Render the 4 circular photo category toggles under the search bar."""
    selected = st.session_state["selected_interests"]
    with st.container(key="category_bar"):
        cols = st.columns(4)
        for col, cat in zip(cols, QUICK_CATEGORIES):
            is_active = cat["label"] in selected
            active_class = " active" if is_active else ""
            photo_uri = image_url(cat["image"])
            with col:
                st.html(
                    f"""
                    <div class="cat-orb-wrap">
                        <div class="cat-photo-circle{active_class}">
                            <img src="{photo_uri}" alt="{cat['alt']}" />
                        </div>
                    </div>
                    """
                )
                st.button(
                    cat["label"],
                    key=f"cat_btn_{cat['label']}",
                    type="primary" if is_active else "secondary",
                    icon=":material/check:" if is_active else None,
                    on_click=toggle_interest,
                    args=(cat["label"],),
                    width="stretch",
                )


def render_traveller_stepper(key_prefix: str, show_presets: bool = False) -> None:
    """Render tactile minus/plus traveller-count controls synced to session state."""
    count = st.session_state["travellers"]
    label_word = "traveller" if count == 1 else "travellers"

    with st.container(key=f"{key_prefix}_traveller_stepper"):
        col_minus, col_val, col_plus = st.columns([1, 1.8, 1], vertical_alignment="center")
        with col_minus:
            st.button(
                "−",
                key=f"{key_prefix}_minus",
                disabled=count <= 1,
                on_click=change_travellers,
                args=(-1,),
                width="stretch",
            )
        with col_val:
            st.html(
                f"""
                <div class="triplore-stepper-display">
                    <span class="triplore-stepper-count">{count}</span>
                    <span class="triplore-stepper-label">{label_word}</span>
                </div>
                """
            )
        with col_plus:
            st.button(
                "+",
                key=f"{key_prefix}_plus",
                disabled=count >= 20,
                on_click=change_travellers,
                args=(1,),
                width="stretch",
            )

    if show_presets:
        preset_cols = st.columns(len(TRAVELLER_PRESETS))
        for col, (preset_label, preset_val) in zip(preset_cols, TRAVELLER_PRESETS):
            with col:
                st.button(
                    preset_label,
                    key=f"{key_prefix}_preset_{preset_val}",
                    type="primary" if count == preset_val else "secondary",
                    on_click=set_travellers,
                    args=(preset_val,),
                    width="stretch",
                )


def render_month_selector(key_prefix: str) -> None:
    """Render an interactive 4x3 travel-month selector with calendar season badge."""
    active_month = st.session_state["travel_month"]
    season = MONTH_SEASONS[active_month]

    st.html(
        f"""
        <div class="triplore-control-header">
            <span class="triplore-control-title">Preferred travel month</span>
            <span class="triplore-season-tag">{active_month} &middot; {season}</span>
        </div>
        """
    )

    with st.container(key=f"{key_prefix}_month_grid"):
        for row_start in range(0, 12, 4):
            row_cols = st.columns(4, gap="small")
            for col, month in zip(row_cols, TRAVEL_MONTHS[row_start : row_start + 4]):
                is_active = month == active_month
                short_name = month[:3]
                with col:
                    st.button(
                        short_name,
                        key=f"{key_prefix}_month_{short_name}",
                        type="primary" if is_active else "secondary",
                        icon=":material/check:" if is_active else None,
                        on_click=set_travel_month,
                        args=(month,),
                        width="stretch",
                    )


def render_preference_grid(key_prefix: str) -> None:
    """Render all 6 travel preferences with clear selected/unselected toggle states."""
    selected = st.session_state["selected_interests"]
    st.html(
        f"""
        <div class="triplore-control-header">
            <span class="triplore-control-title">Travel preferences</span>
            <span class="triplore-season-tag">{len(selected)} of {len(ALL_INTERESTS)} selected</span>
        </div>
        """
    )

    with st.container(key=f"{key_prefix}_pref_grid"):
        for row_start in range(0, len(ALL_INTERESTS), 3):
            row_cols = st.columns(3, gap="small")
            for col, interest in zip(row_cols, ALL_INTERESTS[row_start : row_start + 3]):
                is_active = interest in selected
                with col:
                    st.button(
                        interest,
                        key=f"{key_prefix}_pref_{interest}",
                        type="primary" if is_active else "secondary",
                        icon=":material/check_circle:" if is_active else ":material/add_circle_outline:",
                        on_click=toggle_interest,
                        args=(interest,),
                        width="stretch",
                    )


def render_trip_summary() -> None:
    """Display the animated trip summary card (honest Phase 1 preview — no fake live data)."""
    dest = st.session_state["submitted_destination"]
    if not dest:
        return

    count = st.session_state["travellers"]
    traveller_text = f"{count} traveller" if count == 1 else f"{count} travellers"
    active_month = st.session_state["travel_month"]
    season = MONTH_SEASONS[active_month]

    safe_dest = html.escape(dest)
    with st.container(key="summary_panel"):
        st.html(
            f"""
            <div class="triplore-breadcrumb">
                <span>Discover</span>
                <span>&#8250;</span>
                <span class="current">Trip preview: {safe_dest}</span>
            </div>
            """
        )

        top_left, top_mid, top_right = st.columns([3.2, 1.1, 1.1], vertical_alignment="center")
        with top_left:
            st.subheader(f"{dest}", icon=":material/location_on:")
        with top_mid:
            st.button(
                "Edit trip",
                key="summary_edit_trip",
                icon=":material/edit:",
                on_click=set_nav,
                args=("Planner",),
                width="stretch",
            )
        with top_right:
            st.button(
                "Back",
                key="clear_summary",
                icon=":material/close:",
                on_click=clear_destination,
                width="stretch",
            )

        m1, m2, m3 = st.columns([1.1, 1.1, 1.4], vertical_alignment="center")
        with m1:
            st.metric("Destination", dest)
        with m2:
            st.metric("Month", f"{active_month[:3]} ({season})")
        with m3:
            st.caption("Adjust travellers:")
            render_traveller_stepper("summary")

        interests = st.session_state["selected_interests"]
        if interests:
            chips_html = "".join(f'<span class="triplore-tag-chip">{item}</span>' for item in interests)
            st.html(f'<div class="triplore-result-tags">{chips_html}</div>')
        else:
            st.caption(f"{traveller_text} · No preferences selected yet — click Edit trip or tap a category orb.")

        st.info(
            "In Phases 2 to 6, searching will call the FastAPI backend via HTTP GET to load live "
            "coordinates, weather, and nearby attractions from Open-Meteo and OpenStreetMap.",
            title="Live API connection comes next",
            icon=":material/info:",
        )


def render_popular_destinations() -> None:
    """Render the 3D Popular Destinations showcase with live mode switching."""
    head_left, head_right = st.columns([2.4, 2.2], vertical_alignment="center")
    with head_left:
        st.html(
            """
            <div>
                <h2 class="triplore-sec-title">Popular destinations</h2>
                <div class="triplore-sec-sub">Hover cards for 3D depth or switch the 3D style.</div>
            </div>
            """
        )
    with head_right:
        mode = st.segmented_control(
            "3D card style",
            options=["Perspective tilt", "Floating deck", "Classic"],
            default=st.session_state["card_3d_mode"],
            label_visibility="collapsed",
            key="card_3d_mode_picker",
        )
        if mode:
            st.session_state["card_3d_mode"] = mode

    mode_class_map = {
        "Perspective tilt": "mode-tilt",
        "Floating deck": "mode-deck",
        "Classic": "mode-classic",
    }
    mode_cls = mode_class_map.get(st.session_state["card_3d_mode"], "mode-tilt")

    wishlist = st.session_state["wishlist"]
    cols = st.columns(3, gap="medium")

    for idx, (col, item) in enumerate(zip(cols, POPULAR_DESTINATIONS)):
        is_saved = item["name"] in wishlist
        heart_symbol = "&#9829;" if is_saved else "&#9825;"
        heart_cls = " saved" if is_saved else ""
        img_uri = image_url(item["image"])
        tags_text = " · ".join(item["interests"][:3])

        with col:
            st.html(
                f"""
                <div class="triplore-card-stage delay-{idx}">
                    <div class="triplore-dest-card {mode_cls} pos-{idx}">
                        <img class="triplore-bg-img" src="{img_uri}" alt="{item['alt']}" />
                        <span class="triplore-card-badge">{item['badge']}</span>
                        <span class="triplore-card-heart{heart_cls}">{heart_symbol}</span>
                        <div class="triplore-card-body">
                            <div class="triplore-card-name">{item['name']}</div>
                            <div class="triplore-card-sub">{item['subtitle']}</div>
                            <div class="triplore-card-tags">{tags_text}</div>
                        </div>
                    </div>
                </div>
                """
            )
            with st.container(key=f"dest_actions_{item['name']}"):
                btn_explore, btn_save = st.columns([1.45, 1])
                with btn_explore:
                    st.button(
                        "Explore",
                        key=f"explore_{item['name']}",
                        icon=":material/arrow_forward:",
                        type="primary",
                        on_click=select_destination,
                        args=(item["name"],),
                        width="stretch",
                    )
                with btn_save:
                    st.button(
                        "Saved" if is_saved else "Save",
                        key=f"save_{item['name']}",
                        icon=":material/favorite:" if is_saved else ":material/favorite_border:",
                        on_click=toggle_wishlist,
                        args=(item["name"],),
                        width="stretch",
                    )


def render_seasonal_banner() -> None:
    """Render the deep ocean-teal Summer Getaway banner with white pill CTA."""
    banner_uri = image_url("banner_getaway.jpg")
    st.html(
        f"""
        <div class="triplore-banner">
            <img class="triplore-bg-img" src="{banner_uri}"
                 alt="Traveler in a straw sun hat overlooking emerald mountain valleys and a turquoise lake" />
            <div class="triplore-banner-text">
                <div class="triplore-banner-eyebrow">Trip planner</div>
                <h2 class="triplore-banner-title">Summer getaway &#9728;</h2>
                <p class="triplore-banner-desc">
                    Pick your travel month, travellers, and interests. Real weather and nearby places connect next.
                </p>
            </div>
            <svg class="triplore-banner-doodle" width="120" height="58" viewBox="0 0 120 58" fill="none">
                <path d="M4 50 C 28 46, 52 16, 86 24" stroke="rgba(255,255,255,0.65)"
                      stroke-width="2" stroke-dasharray="5 5" fill="none"/>
                <path d="M84 24 L106 11 L96 31 L91 25 Z" fill="rgba(255,255,255,0.88)"/>
            </svg>
        </div>
        """
    )
    with st.container(key="banner_cta_wrap"):
        st.button(
            "Plan a trip",
            key="banner_plan_btn",
            icon=":material/arrow_forward:",
            on_click=set_nav,
            args=("Planner",),
        )


def render_planner_view() -> None:
    """Interactive travel planner with custom stepper, month grid, and preference toggles."""
    with st.container(key="planner_panel"):
        top_l, top_r = st.columns([3.6, 1.2], vertical_alignment="center")
        with top_l:
            st.subheader("Plan your travel details", icon=":material/luggage:")
            st.caption("Every change updates your trip preview instantly.")
        with top_r:
            st.button(
                "Back home",
                key="planner_back_home",
                icon=":material/arrow_back:",
                on_click=set_nav,
                args=("Home",),
                width="stretch",
            )

        with st.form("planner_destination_form", border=False):
            col_dest, col_go = st.columns([3.5, 1.2], vertical_alignment="bottom")
            with col_dest:
                destination = st.text_input(
                    "Destination name",
                    value=st.session_state["destination_query"],
                    placeholder="For example: Goa, Kyoto, Manali, or Bali",
                )
            with col_go:
                submitted = st.form_submit_button(
                    "Search",
                    type="primary",
                    icon=":material/search:",
                    width="stretch",
                )

        if submitted:
            cleaned = destination.strip()
            if not cleaned:
                st.warning(
                    "Please enter a destination name before searching.",
                    title="Destination required",
                    icon=":material/warning:",
                )
            else:
                st.session_state["destination_query"] = cleaned
                st.session_state["submitted_destination"] = cleaned
                st.toast(
                    f"Trip preview updated for {cleaned}!",
                    icon=":material/check_circle:",
                )

        st.space("small")
        col_trav, col_month = st.columns([1.05, 1.35], gap="large")
        with col_trav:
            st.html(
                """
                <div class="triplore-control-header">
                    <span class="triplore-control-title">Number of travellers</span>
                </div>
                """
            )
            render_traveller_stepper("planner", show_presets=True)
        with col_month:
            render_month_selector("planner")

        st.space("small")
        render_preference_grid("planner")

    render_trip_summary()


def render_wishlist_view() -> None:
    """Display destinations saved via the heart button."""
    with st.container(key="wishlist_panel"):
        st.subheader("Saved wishlist", icon=":material/favorite:")
        wishlist = st.session_state["wishlist"]

        if not wishlist:
            st.caption("No saved places yet. Tap Save on any destination card on the Home tab.")
            st.button(
                "Browse destinations",
                key="wishlist_back_home",
                type="primary",
                icon=":material/explore:",
                on_click=set_nav,
                args=("Home",),
            )
            return

        saved_items = [d for d in POPULAR_DESTINATIONS if d["name"] in wishlist]
        cols = st.columns(max(1, len(saved_items)))
        for col, item in zip(cols, saved_items):
            img_uri = image_url(item["image"])
            with col:
                st.html(
                    f"""
                    <div class="triplore-dest-card mode-tilt" style="height:220px;">
                        <img class="triplore-bg-img" src="{img_uri}" alt="{item['alt']}" />
                        <div class="triplore-card-body">
                            <div class="triplore-card-name">{item['name']}</div>
                            <div class="triplore-card-sub">{item['subtitle']}</div>
                        </div>
                    </div>
                    """
                )
                c1, c2 = st.columns(2)
                with c1:
                    st.button(
                        "Explore",
                        key=f"wish_explore_{item['name']}",
                        type="primary",
                        on_click=select_destination,
                        args=(item["name"],),
                        width="stretch",
                    )
                with c2:
                    st.button(
                        "Remove",
                        key=f"wish_remove_{item['name']}",
                        on_click=toggle_wishlist,
                        args=(item["name"],),
                        width="stretch",
                    )


def render_interests_view() -> None:
    """Let users toggle all 6 travel interests and see matching places."""
    with st.container(key="interests_panel"):
        st.subheader("Travel interests", icon=":material/tune:")
        st.caption("Pick what you enjoy — highlighted destinations match your current picks.")

        render_preference_grid("interests")

        matches = [
            d for d in POPULAR_DESTINATIONS
            if any(tag in st.session_state["selected_interests"] for tag in d["interests"])
        ]
        st.space("small")
        if matches:
            st.markdown("**Matching featured destinations:**")
            for item in matches:
                overlap = [t for t in item["interests"] if t in st.session_state["selected_interests"]]
                st.markdown(f"- **{item['name']}** ({item['subtitle']}) — matches {', '.join(overlap)}")
        else:
            st.caption("Select one or more interests above to see matching destinations.")


def render_roadmap_view() -> None:
    """Show the clean 7-phase Triplore development roadmap."""
    with st.container(key="roadmap_panel"):
        st.subheader("Project roadmap", icon=":material/map:")
        st.caption("We are building Triplore step by step so every piece is easy to explain.")
        for phase, desc, done in ROADMAP_PHASES:
            badge = ":green-badge[Done]" if done else ":gray-badge[Upcoming]"
            st.markdown(f"{badge} **{phase}:** {desc}")


def render_bottom_nav() -> None:
    """Render the dark ocean-teal bottom navigation bar matching the photo."""
    active = st.session_state["active_nav"]
    wish_count = len(st.session_state["wishlist"])
    wish_label = f"Wishlist ({wish_count})" if wish_count else "Wishlist"

    nav_items = [
        ("Home", "Home", ":material/home:"),
        ("Planner", "Planner", ":material/luggage:"),
        ("Wishlist", wish_label, ":material/favorite:"),
        ("Interests", "Interests", ":material/explore:"),
        ("Roadmap", "Roadmap", ":material/map:"),
    ]

    with st.container(key="bottom_nav_shell"):
        cols = st.columns(5)
        for col, (key_name, label, icon) in zip(cols, nav_items):
            with col:
                st.button(
                    label,
                    key=f"nav_{key_name}",
                    type="primary" if active == key_name else "secondary",
                    icon=icon,
                    on_click=set_nav,
                    args=(key_name,),
                    width="stretch",
                )


# ---------------- Main script execution ----------------
st.set_page_config(
    page_title="Triplore — Discover. Travel. Remember.",
    page_icon=":material/travel_explore:",
    layout="wide",
)

init_session_state()

# Load stylesheet from separate file (keeps Python clean & beginner-friendly)
css_text = STYLES_PATH.read_text(encoding="utf-8")
st.html(f"<style>{css_text}</style>")

# 0. Fixed softly blurred background video across the entire dashboard viewport
render_outer_video_backdrop()

# 1. Hero & destination input box with the looping first-minute video behind it
hero_fallback = image_url("hero_scene.jpg")
st.html(
    f"""
    <style>
        .st-key-hero_stage {{
            background-image: url('{hero_fallback}');
            background-size: cover;
            background-position: right center;
        }}
    </style>
    """
)
with st.container(key="hero_stage"):
    with st.container(key="hero_video_layer"):
        st.iframe(
            "/app/static/video_bg.html?mode=hero&v=3",
            height=580,
            tab_index=-1,
            alt="Looping travel video behind the destination search box",
        )
    render_hero()
    render_search_pill()

# 2. Glossy 3D colored category orbs bar
render_category_bar()

# 4. Active view content inside padded area
with st.container(key="main_content_pad"):
    current_view = st.session_state["active_nav"]
    if current_view == "Home":
        render_trip_summary()
        render_popular_destinations()
        st.space("small")
        render_seasonal_banner()
    elif current_view == "Planner":
        render_planner_view()
    elif current_view == "Wishlist":
        render_wishlist_view()
    elif current_view == "Interests":
        render_interests_view()
    elif current_view == "Roadmap":
        render_roadmap_view()

# 5. Dark ocean-teal bottom navigation bar
render_bottom_nav()
