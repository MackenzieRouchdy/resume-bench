# Christopher Coco

**Senior Staff Software Engineer**

[coco@alumni.rice.edu](mailto:coco@alumni.rice.edu) | <https://angstrom.io> | San Francisco, CA, US

- **LinkedIn**: [cacoco](https://www.linkedin.com/in/cacoco/)
- **GitHub**: [cacoco](https://github.com/cacoco)

## Summary

I like to build scalable things.

And drink coffee.

I am a Principal-level Software Engineer located in San Francisco, CA. I have many years of experience specializing in Distributed Systems, Platform Infrastructure, API Design & Frameworks, and Open Source Software. I pride myself on mentorship and I get a great sense of accomplishment from helping others realize they belong.

## Experience

### Sr. Staff Software Engineer — Twitter (2012-10-31 – 2022-11-30)

Software engineer working at a Principal level across the company, primarily in the Platform (infrastructure) organization. Throughout my time at Twitter and in my various roles, I have actively focused on making a positive impact, including:

[@Blackbirds](https://twitter.com/blackbirds) Employee Resource Group Lead [2015-2016].

Volunteer and volunteer coordinator - [Tenderloin Technology Lab at St. Anthony's](https://www.stanthonysf.org/services/tech-lab/) [2012 - 2016].

Twitter Engineering Mentor Program, New Hire & Intern mentor.

Twitter Open Source Shepherd and Technical Design Shepherd for many infrastructure and product projects.

Founding member of Engineering Interview Process standardization ("Luna" Process) and founding interview shepherd (+1 reviewer model). Luna Process course instructor for new hires.

Multiple-time attendee to conferences for recruiting and candidate interviewing on behalf of multiple teams (Tapia, NSBE, Grace Hopper)&nbsp;[[1](https://blog.twitter.com/engineering/en_us/topics/insights/2016/twitter-goes-to-nsbe42)] [[2](https://twitter.com/judyc/status/568240999409037313)] [[3](https://twitter.com/Tapia_con/status/568271071931187200)] [[4](https://twitter.com/Blackbirds/status/713034148663824384)] [[5](https://twitter.com/Blackbirds/status/713107693360119808)] [6] [[7](https://twitter.com/gpena/status/713525245680832516)].

Twitter [Earlybird Camp](https://twitterearlybirdcamp.splashthat.com/) interviewer, mentor & judge, Twitter [#FirstFlight](https://nov2017firstflight.splashthat.com/) interviewer, panelist & [Twitter Academy](https://twitteracademy21.splashthat.com/) cultural mentor.

Introduction to [Finatra](https://github/twitter/finatra) course instructor.

Open source at Twitter course material reviewer and instructor.

Mentor for multiple University of San Francisco Computer Science [Capstone Projects](https://www.usfca.edu/arts-sciences/programs/undergraduate/computer-science/capstone-project) [2018]

Member of the Twitter Technical Architecture Group (TAG).

Co-chair, member, and multiple working group leader of the Platform Infrastructure senior IC Group (Platforum).

Member of the Twitter Engineering Migrations Working Group (MWG); helped plan, execute, and track technology migrations across engineering.

Constant cross-team work to improve Developer Experience and increase developer productivity.

A recognized leader in the area of JVM logging technologies.

Supported thousands of internal and external customers of the Finatra framework; frequent contributor to other teams' projects, and a champion of testing and writing tests.

### Technical Lead - Compute Integrations Team — Twitter (2022-05-31 – 2022-11-30)

The Compute organization provided a scalable, efficient, and cost-effective computing platform for all of Twitter. The Compute Integrations Team was responsible for integrating Kubernetes with various Twitter-specific technologies like Service Discovery, application configuration federation, application observability, and chargeback. The team was also fully responsible for the Compute-org-managed Kubernetes clusters in GCP.

Work to optimize service discovery in Kubernetes clusters by moving the service discovery infrastructure in Kubernetes to be regional (in this case per data center) rather than per cluster.

Work to design an automated way of on-premise Kubernetes cluster discovery and registration for better integration into existing Twitter infrastructure and more visibility and introspection into the running clusters.

High-priority work to secure the global package store infrastructure ("Packer"):

&emsp;&mdash;&nbsp;Java-based Finatra service with a python client. The client is distributed on developer laptops, via the package store for other infrastructure components, e.g. CI/CD components for package retrieval, and via a Linux RPM for data center host management infrastructure services.

&emsp;&mdash;&nbsp;Work involved updating the server to support both internal mutual-TLS (mTLS) and TLS (in addition to Kerberos) and updating the Python client to ensure it negotiated connections from the various locations of deployment correctly (either mTLS where a client certificate could be presented or via TLS where Kerberos was also in use).

&emsp;&mdash;&nbsp;A massive undertaking to update all instances of the distributed Python client which involved multiple Puppet runs to release new versions to the data center machines (with minimal documentation and a dwindling number of experts around to ensure that catastrophe was avoided).

### Technical Lead - Twitter Open Source Program Office — Twitter (2021-01-31 – 2022-05-31)

Developed internal GitHub API HTTP client in Scala.

Developed Open Source project cataloging service pulling data from GitHub on Twitter Open Source projects and uploading to a set of BigQuery tables in order to allow Product Managers access for developing insights into Twitter's open source landscape.

Unowned 3rd Party dependency Working Group Lead: helped to come up with the definition and tiers of ownership for 3rd party libraries in the central code monorepo. Worked to catalog and find owners for all unowned JVM 3rd party libraries in the central code monorepo.

Creator of the [Open Source Project status model](https://opensource.twitter.dev/status/#active) and associated labels.

Led the discussion and work to decide on a standard metadata description for Open Source projects extensible to internal projects to help with the "system comprehension" work to register and catalog internal services.

Proposed, led, and assisted various technology migration efforts across engineering as part of the Twitter Migrations Working Group (MWG).

Maintained and improved the internal "GitHub Manager" service -- originally an intern project written in Python. Added mTLS support and distributed logging as well as Okta integration for login.

Served as company GitHub administrator, supporting engineers open sourcing new projects and GitHub repository membership maintenance and administration.

Wrote the primer on "How to open source code at Twitter" and technical documentation on using GitHub actions and performing open source releases via the OSSRH.

### Senior Member, Core Systems Libraries (CSL) Team — Twitter (2016-01-31 – 2021-01-31)

The Core Systems Libraries team was responsible for developing, supporting, and maintaining the foundational Twitter-stack libraries for distributed systems. Thousands of internal Twitter microservices and numerous Open Source consumers consumed and extended these libraries.

The Open Source Twitter-stack projects owned by the CSL team include the following:

&emsp;&mdash;&nbsp;Util:&nbsp;[https://github.com/twitter/util](https://github.com/twitter/util)

&emsp;&mdash;&nbsp;Scrooge:&nbsp;[https://github.com/twitter/scrooge](https://github.com/twitter/scrooge)

&emsp;&mdash;&nbsp;Finagle:&nbsp;[https://github.com/twitter/finagle](https://github.com/twitter/finagle)

&emsp;&mdash;&nbsp;TwitterServer:&nbsp;[https://github.com/twitter/twitter-server](https://github.com/twitter/twitter-server)

&emsp;&mdash;&nbsp;Finatra:&nbsp;[https://github.com/twitter/finatra](https://github.com/twitter/finatra)

&emsp;&mdash;&nbsp;Dodo:&nbsp;[https://github.com/twitter/dodo](https://github.com/twitter/dodo)

Creator and maintainer of internal microservice scaffolding library ("Beaker") for easily creating new Finatra-based microservices and applications.

Creator and maintainer of the Finatra framework & primary [documentation](https://twitter.github.io/finatra/) author.

Provided Finatra support to both internal and [external](https://gitter.im/twitter/finatra) users.

Creator and maintainer of the Dodo project builder and [associated GitHub Action](https://github.com/twitter/dodo-build).

Creator and maintainer of several Twitter Util projects:

&emsp;&mdash;&nbsp;[util-slf4j-api](https://github.com/twitter/util/tree/develop/util-slf4j-api)

&emsp;&mdash;&nbsp;[util-slf4j-jul-bridge](https://github.com/twitter/util/tree/develop/util-slf4j-jul-bridge)

[&emsp;&mdash;&nbsp;util-validator](https://github.com/twitter/util/tree/develop/util-validator)&nbsp;&&nbsp;primary&nbsp;[documentation](https://twitter.github.io/util/guide/util-validator/index.html)&nbsp;author

&emsp;&mdash;&nbsp;[util-jackson](https://github.com/twitter/util/tree/develop/util-jackson)&nbsp;&&nbsp;primary&nbsp;[documentation](https://twitter.github.io/util/guide/util-jackson/index.html)&nbsp;author

&emsp;&mdash;&nbsp;[util-reflect](https://github.com/twitter/util/tree/develop/util-reflect)

&emsp;&mdash;&nbsp;[util-mock](https://github.com/twitter/util/tree/develop/util-mock)

A [primary contributor](https://github.com/twitter/util/graphs/contributors?type=a) to the Twitter Util library.

A [primary contributor](https://github.com/twitter/twitter-server/graphs/contributors) to the TwitterServer server framework.

Helped various framework and library technology migration efforts across engineering.

### Technical Lead Data API Team — Twitter (2013-04-30 – 2016-01-31)

Architect and Senior Engineer for [Nielsen Twitter TV Rating (NTTR) System](https://blog.twitter.com/official/en_us/a/2012/coming-soon-nielsen-twitter-tv-rating.html) ("Project Kingfisher").

Led requirements gathering with Nielsen -- functioning as PM, and TL through the first 3 phases of the project. The team eventually expanded to 4 full-time engineers, a PM, TPM, and a partner engineer.

Project expanded to other partners in different global markets: Japan, Italy, Spain, Great Britain, Australia, and France in addition to Nielsen in the US.

The design is a self-repairing task system that ingested Tweet IDs about particular TV shows in a market from partners. These came in hourly buckets for reporting which the system would use to then crank over Twitter's engagement data on each Tweet to return anonymized hourly bucketed information on authors and user engagements. 

The system maintained a "sandbox" set of endpoints which were the first to be rolled with updates such that partners could validate against incoming changes without affecting production workloads.

The project included creating one of the first Scala clients for the internal Blobstore (internal AWS S3 equivalent)

Also included creating one of the first Scala clients to the internal "NoSQL" K/V store: [Manhattan](https://www.wired.com/2014/04/twitter-manhattan/)

Architect and Senior Engineer for Twitter 2014 Midterm Election framework powering the 2014 Midterm election dashboard: https://blog.twitter.com/en_us/a/2014/introducing-the-twitter-us-2014-election-website.

Maintainer of the primary client event ingestion system ("Rufous") which powered all company metrics and ML models.

Performed due diligence on target companies for acquisition.

Created and open-sourced [v2 of the Finatra framework](https://blog.twitter.com/engineering/en_us/a/2015/finatra-20-the-fast-testable-scala-services-framework-that-powers-twitter).

Summer intern mentor.

### Senior Member, The API Team — Twitter (2012-10-31 – 2013-04-30)

Ported many Twitter [Ruby-on-Rails](https://rubyonrails.org/) application API endpoints to new [Scala](https://www.scala-lang.org/)-based service (while learning Scala).

Helped create a ["tap compare"](https://medium.com/@lfgcampos/tap-compare-testing-2b8bedce1779) system for validating new Scala-based API endpoints against existing Rails endpoints.

Optimized bare-metal deployments of massive Scala application ("Woodstar") serving migrated Twitter API endpoints

Summer intern mentor.

Active in interviewing and hiring new engineers.

### Principal Engineer/Architect — Flite (2012-02-28 – 2012-10-31)

Returned to Flite in a lesser management role after a stint at Heroku with the hope to focus more as an individual contributor.

Served as manager of the company Operations team and performed the role of systems architect, code reviewer, lead engineer, and DevOps engineer. In my spare time, I function as a platform architect, code reviewer, and dev-tool implementer. 

Created an internal developer tool (Ruby gem) for automating mundane developer tasks. 

Worked on moving the company over from subversion to git and Github for code repository. 

Prototyped new metrics workflow architecture using AWS Java SDK to submit jobs to AWS EMR and made use of SQS and SNS to monitor and report on re-tries and failures. 

Prototyped a new application deployment system using AWS Simple workflow. 

Worked on a new architecture for metrics collection and aggregation using AWS HBase support.

Co-inventor on US Patent No. 20130007108: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130007108.

### Senior Member, Technical Staff — Heroku (2011-10-31 – 2012-02-28)

Heroku (pronounced her-OH-koo) is a polyglot cloud application platform for building and deploying web apps.

Worked on platform payment system, migrating applications from Rails 2.x to Rails 3.x. Architected new event-based billing system to integrate with core event processor to allow for better billing precision.

Worked on third-party integration ("add-ons") API to genericize disparate pieces into a coherent system.

Prototyped internal metrics system using Clojure and ClojureScript to funnel data from Splunk forwarders to internal "visibility" systems for analysis of platform metrics.

### Director of Engineering — Widgetbox (2007-05-31 – 2011-07-31)

Principle Engineer serving as Director of Engineering.

Helped grow the company from a 9-person team to 60+ employees including setting up new development and QA practices, introducing build, release, and continuous integration systems, and mentoring and leading other developers.

Implemented company pixel-based tracking mechanism metrics collection infrastructure. 

Developed Hadoop + Hive framework for MapReduce enormous amount of data collected on ads running in the wild. Expanded real-time metrics collection and reporting infrastructure using Redis via the JRedis library for Java.

Architected and implemented a company self-service recurring billing payment system. 

Helped implement Memcached caching layer around DAOs using aspects. Helped architect and implement re-design to the serving platform.

Helped to design and implement scalable feed and content proxies using Memcached and CDN caching. Implemented a feed aggregator and builder using Java, AWS SimpleDB and S3.

Implemented a company URL shortening service in Java using a distributed counter in SimpleDB.

Set up and maintained a continuous integration environment using Hudson and Sonar.

Helped design & implement testable code infrastructure using Spring IoC framework, Hibernate, and TestNG.

Implemented automated regression test framework using Selenium/Webdriver. Prototyped with Selenium IDE, Selenium RC, and Selenium Grid.

Implemented a Maven build process to replace homegrown Ant solution. Set up internal Nexus repository and became de-facto release engineer.

Helped answer and debug customer & end-user support issues. Primary second-level support for self-service billing and payment-related issues.

Served as a member of the company operations team. Provided on-call 24x7 support for application infrastructure and development liaison to the team. Contributed to operations roadmap, priorities, infrastructure, and development.

### Senior Software Engineer, GameSpot  (CNET Entertainment, CNET Networks) — GameSpot (2006-01-31 – 2007-02-28)

Architected and implemented a distributed Java server solution for managing large-size media content downloads from CNET's stack to a windows client service.

Built a component for managing system bandwidth at the point of download based on SNMP monitoring (using SNMP4J).

Prototyped a P2P-based solution for chunking and distributing content across non-fee-based users for exclusive use by fee-based subscribers.

Developed a Java web service in-game score reporting and tournament management tool for integration with GameSpot's tournament management architecture.

Interviewed and hired the client-side development team.

Co-inventor on US Patent No. 20090327079: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20090327079.

### Senior Programmer/Analyst, IS&T Retail Internet Applications — Apple Computer, Inc. (2005-02-28 – 2005-11-30)

Led onshore development for point-of-sale client/server solution for Apple Retail stores.

Designed solutions, performed code reviews and managed integration with an offshore component.

Re-designed and re-wrote legacy POS server using an SOA approach in Java.

Added more scalability and redundancy to POS system by adding in-store infrastructure.

Helped troubleshoot in-store issues with retail staff over phone.

Architected and implemented new Java server application and stack behind Apple's EasyPay™ mobile point-of-sale solution -- implemented on a strict and very tight timeline. See: https://appleinsider.com/articles/05/12/30/easypay_a_big_success_at_apple_retail_stores

https://appleinsider.com/articles/09/11/03/exclusive_look_at_apples_new_ipod_touch_based_easypay_checkout

Provided technical direction and code for client-side functionality running on Symbian devices.

Helped develop processes to aid in the software development process including source-code management and build & release processes.

Interviewed and built out onshore team (both full-time and contractor positions).

### Senior Software Engineer, Application Builder Team — Vignette, Corp. (2002-09-30 – 2004-11-30)

(via Epicentric, Inc. acquisition)

Architected and wrote company Web Services for Remote Portlets (WSRP) Producer.

Created a generic "web-service" parser. Given a location to a WSDL file (either URL or via browsing UDDI), the code could read all operations and expose them as remote procedure calls consumable by the rest of the server framework. This allowed for great extensibility inside of the company's Application Builder product.

Developed a Java web-services toolkit to aid in integrating various company products. The toolkit provided a flexible way to expose each product's API as a web service wrapped in WS-Security.

Served as representative and voting member on the WSRP TC.

Functioned as an editor and contributor to the WSRP TC Frequently Asked Questions (FAQ) document for version 1.0 of the protocol (https://www.oasis-open.org/committees/download.php/10953/wsrp-faq-draft-0.30.html).

### Senior Software Engineer, Module Team — Epicentric, Inc. (2000-12-31 – 2002-09-30)

Designed and implemented custom Java object-oriented web modules to run within the company's portal framework.

Designed and created portlet applications to integrate with the company's proprietary content management system as well as with Outlook Email & Outlook Tasks.

Implemented a single-sign-on (SSO) solution into the server application which allowed for pluggable SSO authorities.

The company was acquired by Vignette, Corp.

### Consultant, E-Commerce and Web Solutions Group — Context Integration (1999-08-31 – 2000-12-31)

With one other engineer, wrote a Java administrator interface for an intranet community framework. The tool was integrated with third-party tools such as polls, chats, and discussion boards.

Developed with a team of 5 engineers an internet training portal using BroadVision for a computer-based training company.

Integrated Documentum's document management system with a custom Java-based knowledge management system running on BEA's WebLogic application server for a large venture capital firm.

Led quality assurance team in building & testing applications for an internet-based transportation company. Responsibilities included defect tracking, Use-Case management, test planning, and client management.

Implemented functional and load tests using Rational Performance Studio software for numerous projects as part of the Testing team.

### Research Assistant — Rice University Space Physics & Astronomy Department (1997-07-31 – 1999-05-31)

Completed undergraduate senior thesis work on analyzing the unexplained broadening of spectral lines from the Orion Nebula using WFPC2 data obtained from the Hubble space telescope and ground-based data from the W. M. Keck Observatory in Maunakea, Hawai'i.

Served as an assistant researcher for two professors of Astronomy. Tasks included extensive work in spectral line analysis, waves and optics, spectrometry, spectroscopy, and statistical thermodynamics. Used data reduction techniques to quantify previous research results and verify theoretical models with observed data. Work included heavy usage of Unix machines and Unix shells. Performed data reduction and analysis on multiple papers published by the professors. 

Performed basic UNIX administration of the department's UNIX network.

## Education

- **Rice University** — B.A. Physics (Space Physics Option) (1994-08-31 – 1999-05-31)
- **Rice University** — B.A. Studio Art (1994-08-31 – 1999-05-31)
- **Louisiana School for Math, Science and the Arts** — High School Diploma Arts and Math double-focused (1992-12-31 – 1994-12-31)

## Skills

- **Distributed Systems**: Scheduling, Scalability, Client / Server, Fault-tolerance, Concurrency, Microservices, High Availability, Latency, Containers, Java Virtual Machine (JVM), Apache Thrift, Representational State Transfer (REST), Web Services
- **API Design**: Service-Oriented Architecture (SOA), Requirements Gathering, Use Case Analysis, Test Driven Development, JSON, API Development, Customer Support, Open-Source Software
- **Leadership**: Agile Methodologies, Mentorship, Analytical Skills, Prioritization, Requirements Gathering, Servant Leadership
- **Tools, Technologies & Languages**: SQL, MySQL, Java, Scala, XML, JSON, HTML, Shell Scripting, Javascript, K/V stores, Build Systems

## Projects

### [Finatra](https://github.com/twitter/finatra)

Fast, testable, Scala HTTP services built on Twitter-Server and Finagle.

### [Dodo](https://github.com/twitter/dodo)

The Twitter OSS Project Builder.

### [Dodo-Build](https://github.com/twitter/dodo-build)

A Github Action for running Dodo: The Twitter OSS Project Builder.

### [Twitter Util](https://github.com/twitter/util)

Wonderful reusable code from Twitter.

### [TwitterServer](https://github.com/twitter/twitter-server)

Twitter-Server defines a template from which services at Twitter are built.

### [Scrooge](https://github.com/twitter/scrooge)

A Thrift parser/generator.

### [Finagle](https://github.com/twitter/finagle)

A fault tolerant, protocol-agnostic RPC system.

### [clj-ua](https://github.com/cacoco/clj-ua)

A user-agent parser in clojure.

## Awards

- US Patent No. 20090327079 — 2014-11-01 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20090327079 — System and Method for a Delivery Network Architecture
- US Patent No. 20130007108 — 2013-01-03 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130007108 — Live Updates of Embeddable Units

## Certificates

- Black Executive Leadership Program — McKinsey & Company — 2021-08-31 — https://www.credly.com/badges/822c231c-6e31-4c80-b361-79272d48c352?source=linked_in_profile
- Sun Certified Programmer for the Java 2 Platform — 2000-08-11 — Sun Microsystems — https://angstrom.io/images/SunCertJavaProgrammer.pdf

## Publications

- Twitter goes to #NSBE42 — Twitter, Inc. — 2016-03-31 — A wrap-up of Twitter Engineering at the #NSBE42 conference.
- Finatra 2.0: the fast, testable Scala services framework that powers Twitter — Twitter, Inc. — 2015-12-09 — Finatra is a framework for easily building API services on top of Finagle and TwitterServer.

## Languages

- Native Speaker — English
- Elementary — French
- Elementary — Spanish
- Limited working — Portuguese

## Volunteer

- Ultimate Impact — President of the Board of Directors — 2016-12-31 — 2022-12-31
- Code2040 — Mentor — 2018-06-30 — 2018-09-30
- Tenderloin Technology Lab — Personal Tutor — 2012-12-31 — 2016-10-31
- Code2040 — Mentor — 2016-06-30 — 2016-08-31

## Interests

- Reading
- Open Source
- Martial Arts
- Running
- Ultimate Frisbee
