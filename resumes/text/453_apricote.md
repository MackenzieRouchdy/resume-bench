# Julian Tölle

**Infrastructure & Backend**

[julian.toelle97@gmail.com](mailto:julian.toelle97@gmail.com) | Bielefeld, Germany

- **GitHub**: [apricote](https://github.com/apricote)
- **LinkedIn**: [Julian Tölle](https://www.linkedin.com/in/julian-toelle/)
- **Twitch**: [Apricote4](https://twitch.tv/apricote4)
- **XING**: [Julian_Toelle3](https://www.xing.com/profile/Julian_Toelle3/cv)

## Experience

### Cloud Engineer — teuto.net Netzdienste GmbH (2021-04 – Present)

teuto.net provides public and private clouds based on OpenStack,
managed Kubernetes on top of these clouds, and additional services like
consulting or training. Within teuto.net, I worked on the Kubernetes team,
where I was responsible for the next iteration of our managed Kubernetes
offering.

At the beginning of 2021, teuto.net decided to replace the existing custom
tooling for managing Kubernetes clusters with Cluster API and Cluster API
Provider OpenStack. I authored a proposal for the new implementation and
implemented it over the following months. This included GitLab CI
pipelines for building VM images, writing templates for clusters, an
Ansible playbook to bootstrap new Cluster API Management Cluster,
extensive internal documentation and runbooks, Prometheus alerting, an E2E
test pipeline, and a custom Kubernetes operator to tie it all together
into one coherent API.

As I always liked to work upstream, and a stable foundation is necessary
for this offering, I started contributing to Cluster API Provider and
became a reviewer for the project, participating in the office hours and
wherever else help was needed.

When not working on new features, I packaged newly released Kubernetes
versions for our platform and rolled out the changes to our managed
clusters while communicating with our customers about upcoming changes and
maintenance windows.

For 3 months in 2021, I lead an initiative to improve alert fatigue for
our on-call engineers, by analyzing the pains they were experiencing and
then applying a consistent labeling strategy on the alerts, as well as
filtering unwanted alerts in Alertmanager and Prometheus.

- Tech Lead for managed Kubernetes offering
- Upstream contributions to Cluster API Provider OpenStack

### Lead Developer — narando GmbH (2017-07 – 2021-02)

narando provides a crowd-working platform where texts such as magazine
articles and blog posts are recorded by professional narrators and
subsequently published to websites and podcast platforms such as Spotify.
It is a small company, so I wore many hats, often simultaneously, in the 5
years I worked there.

As the Lead Developer, I was responsible for the 3-person dev team. In
that role, I planned the implementation of new features and oversaw our
bi-weekly planning sessions. I introduced modern development practices
such as merge requests and taught the other engineers to get them to excel
at their tasks.

In my role as a Backend Engineer, I planned and implemented a new version
of the production and publishing platforms that power narando, as the
previous proof of concept was hitting its limits. This new platform was
built using multiple Node.js services for different use-cases such as core
production, file handling, post-production, and publishing feeds.

As the Cloud Infrastructure Engineer, I planned and implemented our
infrastructure in AWS. Most of our services were deployed as containers to
ECS and were backed by RDS MySQL. I also built an event queue for our
services on top of SNS+SQS. Everything was configured by Terraform and by
using common templates, new services could be launched in less than a day.

To improve our development velocity and reduce toil, I build automated
pipelines for our services to run tests and linting for each commit
merge request and to automatically release and deploy the services once
they are merged. During the first year we got started with Jenkins but
then switched to GitLab CI because Jenkins needed too much maintenance and
we liked the Gitlab CI syntax better.

- Built out the infrastructure on AWS using mostly container technology (ECS)
- Planned and implemented a Node.js microservice architecture
- Introduced code reviews to improve the code quality and learn from each other

### Software Engineer Infrastructure & Backend — TrackCode GmbH (2016-12 – 2020-04)

TrackCode is a Transport Management System for the last-mile delivery
logistics companies, importing shipment data directly from the customers'
systems and exporting scan events and signatures back to the logistics
networks.

When I joined TrackCode, I initially focused on the Node.js backend
software, which was talking to the Web and Android Apps through a JSON
API and persisting data in MySQL and MongoDB.

Later on, my role at TrackCode shifted and I started working more on
infrastructure and DevOps topics. I planned and implemented a new
development platform for our growing team on top of Kubernetes with
Rancher. To sustainably learn from past issues and avoid being waken up by
alerts, I established a postmortem culture, which helped us fully
explore incidents and solve the root causes.

To improve our confidence and velocity during development and deployment,
I implemented the full CI/CD lifecycle for all of our services, using
Jenkins, Unit Tests, and finally an automated release to Kubernetes.

To help us debug any incidents and investigate for customer support
tickets, we used Splunk, but this proved to be too expensive in the long
run. I developed our alternative monitoring and observability stack using
Graylog, Grafana, and Prometheus. Using these, I also established SLOs for
one of our core metrics, "time to export events".

- Planned and implemented a new development platform on top of Kubernetes
- Established a structured process to analyze incidents (postmortems)
- Implemented a full CI/CD lifecycle for all services (Jenkins, Tests, Release to Kubernetes)

### Working student — narando GmbH (2016-04 – 2017-06)

While finishing my Abitur I started working at narando and started
maintaining the initial proof of concept that was built using Rails.
I was also responsible for our Android app and added offline support to it.

## Education

- **Paderborn University** — Computer Science (2016-10 – 2016-11)
- **Ev. Gymnasium Werther** — Abitur (2008 – 2016-07-01)

## Skills

- **Kubernetes**: Cluster API, Operators, GitOps
- **Node.js**: Typescript, Nest.js
- **CI/CD**: GitLab CI, Jenkins
- **Infrastructure as Code**: Terraform, Ansible
- **Backend Development**: REST APIs
- **Cloud**: AWS, OpenStack, Hetzner Cloud
- **Databases**: Redis, PostgreSQL, MySQL, etcd
- **Go**: kubebuilder

## Projects

### [cluster-api-provider-openstack](https://sigs.k8s.io/cluster-api-provider-openstack)

### [Listory](https://github.com/apricote/Listory)

### [@narando/nest-xray](https://github.com/narando/nest-xray)

### [hcloud-csi-driver](https://github.com/apricote/hcloud-csi-driver)

### [Streaming on Twitch](https://twitch.tv/apricote4)

## Publications

- Various Presentations — https://apricote.github.io/presentations/ — Multiple presentations at local meetups from 2017 to 2019.

Topics included: Kubebuilder, CI/CD practices at my employer,
JavaScript/Node.js patterns and practices

## Languages

- German — Native speaker
- English — Fluent (C2)

## Interests

- Video Games
- Pen & Paper RPGs
- Music
