
# devfind

## Description

devfind is a matchmaking web application powered by Flask, created to connect software developers based on their technical skills. Users can register an account, create a profile with personal information, and select their skills from organized categories. Profiles include an "about me" section, availability, contact information, and GitHub URL. Once logged in, users can search for others with matching skills and view detailed profiles.

The platform is intended to streamline how developers find collaborators or project partners. By focusing on a structured approach to skill presentation, devfind helps reduce noise and mismatches often found in broader job platforms. The search functionality supports filtering based on selected skills, making the discovery process more targeted and efficient. Users don’t need to sift through irrelevant profiles or job listings — matching is built directly on explicit skill overlaps, which helps devfind serve not only as a recruitment tool, but as a networking platform for freelancers, hobbyists, and others.

devfind’s design is responsive and accessible across devices, using Bootstrap 5.3 to ensure smooth performance on desktop and mobile. With a minimalistic interface and intuitive navigation, users can focus on content without distractions. Error handling and flash messages provide clear feedback throughout the authentication and profile editing workflows.

While the current version of devfind focuses on technical matching based on hard skills, the framework could easily be extended to support additional features. Future ideas include user-to-user messaging, endorsements for specific skills, availability calendars, and more granular search filters such as location, years of experience, or preferred collaboration type (remote, in-person, freelance, etc.). The app's structure is designed to accommodate such changes with minimal disruption.

## File-by-File Breakdown

+ **app.py** is the core Flask application. It handles configuration, including loading the `SECRET_KEY`, initializing Flask and the SQLite database, and importing `SKILL_CATEGORIES` from skills.py. Template caching is disabled, and custom headers are applied using `@after_request`.

  The route `/` renders the homepage. `/register` and `/login` manage user authentication, with password validation requiring a minimum length and a special character. `/logout` clears the session. The /profile route loads and updates user data including name, contact info, and skills. It updates all fields and reinserts skills to reflect changes. /search handles the skill-based search using SQL JOINs to find matching developers. `/user/<int:user_id>` displays another user's profile.

+ **skills.py** contains the `SKILL_CATEGORIES` dictionary. This separates the logic of app structure from the data that defines skill groupings, making it easier to maintain or reuse in other projects. Updating or expanding the list of supported technologies becomes a one-line change here.

+ **devfind.db** is the SQLite database file. It includes a users table with fields for username, hashed password, name, about, availability, phone, email, and GitHub URL. The skills table links users to specific skills. The schema is simple and flat, favoring readability and quick development iterations. Indexing strategies were considered but deferred due to the relatively small scale of expected data during development.

+ **templates/** contains Jinja templates. All templates extend `layout.html`, which includes Bootstrap 5.3, the navigation bar, flash message handling, and an AI-generated-content disclaimer comment.

  `index.html` displays a welcome jumbotron with context-aware buttons.
  `register.html` and `login.html` provide authentication forms with client-side validation.
  `profile.html` enables editing of user information and skill selection.
  `search.html` contains the search form, and `search_results.html` displays filtered results.
  `user_profile.html` shows another developer’s information and their skill badges.

+ **static/styles.css** contains the CSS styling. A key component is the `.category-columns` grid, which lays out skill categories in vertical columns for better readability. These columns provide a clear visual separation between frontend, backend, database, DevOps, and other skill groups.

## Key Design Decisions

The project emphasizes modularity by moving skill data into a separate file, keeping application logic cleaner. Separating the search form (`search.html`) from its results (`search_results.html`) simplifies POST handling and improves the user experience.

The skill layout uses a top-to-bottom, column-per-category structure instead of a row-filling approach. This makes the form easier to scan and avoids horizontal scrolling, especially on smaller screens.

Security measures include hashed passwords, input validation, and session control. These were designed with best practices in mind, appropriate for small to medium-sized web applications.

Error handling and user feedback were implemented via Flask’s flashing mechanism, ensuring that users are informed when actions succeed or fail.
