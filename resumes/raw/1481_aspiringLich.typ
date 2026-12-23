#import "@preview/basic-resume:0.2.9": *

// Put your personal information here, replacing mine
#let name = "Brandon Li"
#let location = "Basking Ridge, NJ; Cleveland OH "
#let email = "[email redacted]"
// #let email = "[email redacted]"
#let github = "github.com/aspiringlich"
#let linkedin = "linkedin.com/in/brandon-li-651247380"
#let phone = "[phone redacted]"
#let personal-site = "portfolio.bcli.dev"

#show: resume.with(
  author: name,
  // All the lines below are optional.
  // For example, if you want to to hide your phone number:
  // feel free to comment those lines out and they will not show.
  // location: location,
  email: email,
  github: github,
  linkedin: linkedin,
  // phone: phone,
  personal-site: personal-site,
  accent-color: "#26428b",
  font: "New Computer Modern",
  paper: "us-letter",
  author-position: left,
  personal-info-position: left,
)

/*
* Lines that start with == are formatted into section headings
* You can use the specific formatting functions if needed
* The following formatting functions are listed below
* #edu(dates: "", degree: "", gpa: "", institution: "", location: "", consistent: false)
* #work(company: "", dates: "", location: "", title: "")
* #project(dates: "", name: "", role: "", url: "")
* certificates(name: "", issuer: "", url: "", date: "")
* #extracurriculars(activity: "", dates: "")
* There are also the following generic functions that don't apply any formatting
* #generic-two-by-two(top-left: "", top-right: "", bottom-left: "", bottom-right: "")
* #generic-one-by-two(left: "", right: "")
*/
== Education

#edu(
  institution: "Case Western Reserve University",
  location: "Cleveland, OH",
  dates: dates-helper(start-date: "Aug 2025", end-date: "Present"),
  degree: "Bachelor's of Science, Computer Engineering",

  // Uncomment the line below if you want edu formatting to be consistent with everything else
  // consistent: true
)

#edu(
  institution: "Ridge High School",
  location: "Basking Ridge, NJ",
  dates: dates-helper(start-date: "Sep 2020", end-date: "Jun 2025"),
  degree: "High School Diploma",

  // Uncomment the line below if you want edu formatting to be consistent with everything else
  // consistent: true
)

== Activities

#extracurriculars(
  activity: "CWRU Linux Club",
  dates: dates-helper(start-date: "Sep 2025", end-date: "Present"),
)
- *Vice-President*: Give weekly presentations on technical topics, provide a social space for people interested in technology.
- Sponsor club members to attend tech conferences.
- Host talks / Collaborations with other technical clubs on campus.

#extracurriculars(
  activity: "Technical Philosophy Club",
  dates: dates-helper(start-date: "Aug 2026", end-date: "Present")
)
- *Co-Founder / Vice-President*: Founded at the intersection of various technical clubs; Hosts discussions about technology without requiring the need for deep technical knowledge.
- Presentations and informal discussions on impacts / implications of AI, Effective Altruism, etc.

#project(
  name: "CWRU Baja SAE",
  dates: dates-helper(start-date: "Sep 2025", end-date: "Present"),
  url: "cwrumotorsports.com"
)
- Build, design, and race an off-road vehicle for the Baja SAE competition, worked under the Systems subteam
- Managed Linux system for Raspberry Pi. Implemented CAN Bootloader system, allowing boards to be re-flashed remotely.
- Utilized technologies like CAN, OpenCyphal, ZeroMQ.


#project(
  name: "Ridge Computer Science Club",
  url: "ridgecompsci.club",
  dates: dates-helper(start-date: "Sep 2021", end-date: "Jun 2025"),
)
- *President*: managed club operations, ran workshops, planned events. Personally ran workshops on Web Development and USACO.
- Plan, fund, and host free annual district-wide Hackathon, #link("https://ridgehacks-2025.devpost.com/")[RidgeHacks], with 150+ participants. Coordinate food, speakers, events, judging, etc.


== Experience

#work(
  title: "Summer Internship",
  location: "San Jose, CA",
  company: "Jingce Electronic (USA) Co., LTD",
  dates: dates-helper(start-date: "Jun 2026", end-date: "Aug 2026")
)
- Independently developed #link("https://github.com/aspiringLich/lubrication-controller")[custom software] for automatic calibration and control of pin lubrication machine.
- Developed novel image processing workflow to align lubrication head and mold with sub-millimeter precision.
- Safely interface with industrial equipment: PLC and GigE Vision Cameras.

#work(
  title: "Student Researcher",
  location: "Cleveland, OH",
  company: "Bolton Brush Growth Study Center | Case Western Reserve University",
  dates: dates-helper(start-date: "Oct 2025", end-date: "Present"),
)
- Developed archival software to digitize hundreds of thousands of physical dental films (https://github.com/open-ortho/edu.case.BFD9000)
- Full-stack Django app with REST API to store, organize, and view records from an SQLite database. Utilized bioinformatics technologies like DICOM, SNOMED, and FHIR

#work(
  title: "Student PAC Worker",
  location: "Basking Ridge, NJ",
  company: "Ridge Performing Arts Center",
  dates: dates-helper(start-date: "Oct 2023", end-date: "Jun 2025")
)
- Co-Developed custom software (#link("https://github.com/aspiringLich/miq")[miq]) to control microphones and manage microphone swaps.
- Developed firmware to control LEDs from DMX
- Mixed audio for award-winning drama club (Papermill Playhouse Rising Star Awards: Outstanding Overall Production of a Musical—#link("https://papermill.org/wp-content/uploads/2023/06/2023-RISING-STAR-RECIPIENTS.pdf")[Newsies] & #link("https://papermill.org/wp-content/uploads/2022/06/2022-RSA-Winners.pdf")[Matilda]).

#pagebreak()

== Projects

#project(
  name: "Synthesthesia",
  dates: dates-helper(start-date: "Dec 2024", end-date: "May 2025"),
  url: "github.com/aspiringLich/reactive-led-matrix",
)
- Art / Computer Science independent study: Created music-reactive light curtain displayed in school Art expo
- Researched audio analysis and signal processing. Developed custom implementation of signal processing techniques like Short-Time Fourier Transforms and Harmonic Percussive Separation

#project(
  name: "PaintingCanvas",
  dates: dates-helper(start-date: "Jan 2023", end-date: "Jun 2025"),
  url: "github.com/aspiringLich/PaintingCanvas"
)
- Graphics library making learning programming more visual and engaging. Geared towards absolute beginners, simple as possible while being as capable as possible.
- Currently in-use by all computer science classes at Ridge High School

#project(
  name: "Open Source Software",
  dates: dates-helper(start-date: "Sep 2022", end-date: "Present"),
)
- Contributor to various open source software projects.
- Proficient with Git, GitHub, and PR flow
- Largest contribution: Rewriting the UI styling system of Space Station 14 (#link("https://github.com/space-wizards/space-station-14/pull/29903/")[github.com/space-wizards/space-station-14/pull/29903]), +3,622 LoC, invasive refactor to a large and active repository


== Skills
- *Programming Languages*: JavaScript, TypeScript, Rust, Python, C/C++, HTML/CSS, Java, C\#, SQL
- *Technologies*: Svelte, Tailwind CSS, Git, Linux, Nix/NixOS
