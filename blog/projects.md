---
layout: default
title: Projects
permalink: /projects/
description: Selected open-source projects in medical imaging, neuroimaging and machine learning.
---

<header class="page-intro">
  <h1>Projects</h1>
  <p>
    Selected research software and reproducible code from my work in medical imaging
    and machine learning. Several repositories contain the implementation and analysis
    code behind peer-reviewed papers; each card links to the associated publication.
  </p>
</header>

<section class="projects-section" aria-label="Selected projects">
  <div class="projects-grid">
    {% for project in site.data.projects %}
      <article class="project-card{% if project.featured %} project-card-featured{% endif %}">
        <a class="project-card-media" href="{{ project.repository }}" aria-label="View {{ project.title }} on GitHub">
          <img src="{{ project.image | relative_url }}"
               alt="{{ project.image_alt }}"
               width="{{ project.image_width }}"
               height="{{ project.image_height }}" />
        </a>
        <div class="project-card-body">
          <p class="project-kicker">{{ project.topic }} · {{ project.year }}</p>
          <h2><a href="{{ project.repository }}">{{ project.title }}</a></h2>
          <p class="project-card-description">{{ project.description }}</p>
          <p class="project-publication">{{ project.publication_note }}</p>
          <nav class="project-card-links" aria-label="{{ project.title }} links">
            {% for link in project.links %}
              <a href="{{ link.url }}">{{ link.label }}</a>
            {% endfor %}
          </nav>
        </div>
      </article>
    {% endfor %}
  </div>
</section>
