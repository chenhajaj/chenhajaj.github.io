---
layout: project
title: Incentive design
description: Mechanism design and game theory for platforms, crowdsourcing, teams and kidney exchange, so that acting in one's own interest also serves the group.
img: assets/img/incentive-new.png
importance: 2
category: work
question: "Can rules make selfish choices good for everyone?"
studies:
  - ["Kidney exchange", "rules under which transplant centres do best by reporting every pair"]
  - ["Marketplaces", "when a platform earns more by listing less"]
  - ["Price comparison", "why showing buyers fewer prices can work better"]
  - ["Crowdsourcing", "dummy events that keep workers alert"]
  - ["Teams", "forming groups when everyone has their own preferences"]
  - ["Work under attack", "assigning tasks when an attacker can target the workers"]
outcome: "A strategy-proof, efficient kidney exchange mechanism, tested on data covering 59% of US transplant centres (AAAI 2015)"
featured_label: "Mechanism design publications"
featured_url: "/publications/?line=incentives"
papers_query: "@*[projects~=multi-agent-systems|game-theory|crowdsourcing]*"
---

<p class="intro">People and software agents pursue their own interests, but well-designed rules can make self-interested behaviour lead to good outcomes for everyone. We use mechanism design and game theory to write such rules, from online marketplaces to organ donation.</p>

<h3>Key results</h3>

<ul>
  <li><strong>Kidney exchange.</strong> A credit-based mechanism under which transplant centres do best by reporting all their donor-patient pairs, while the exchange still reaches the maximum overall matching. On data from a national exchange that includes 59% of US transplant centres it gives significant gains (AAAI 2015).</li>
  <li><strong>Platforms that list less.</strong> A platform can earn more by not listing every opportunity it knows of, even when listing is free, so the listing itself is a design decision (ACM EC 2014; Autonomous Agents and Multi-Agent Systems, 2017).</li>
  <li><strong>Comparison shopping.</strong> Showing buyers a selected subset of prices makes a comparison-shopping agent more attractive, tested on real data from five such agents and with human participants (Electronic Commerce Research and Applications, 2015; AAAI 2013).</li>
  <li><strong>Crowdworker attention.</strong> Rewarded dummy events keep workers alert in tasks where the real event is rare (HCOMP 2016; IJCAI 2017).</li>
  <li><strong>Team formation.</strong> A rotating-proposer mechanism that implements a Pareto-efficient subgame-perfect equilibrium of a team formation game (CoopMAS 2017; arXiv 2022).</li>
  <li><strong>Tasks under attack.</strong> When an attacker can target workers, the best assignment of identical tasks can be computed efficiently; for varied tasks the problem is NP-hard (IJCAI 2018).</li>
</ul>

<h3>Approach</h3>

<p>Formal analysis of what a mechanism guarantees (equilibria, strategy-proofness, efficiency), combined with simulations on real market data and experiments with people.</p>
