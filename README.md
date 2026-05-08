---

## Project 2: CRM Lead Scoring Dashboard

## Overview

This module builds a real estate CRM lead scoring prototype using synthetic lead data.

The goal is to help property operations and sales teams prioritise incoming enquiries based on CRM signals such as timeline, budget, inspection intent, pre-approval status, and target suburb match.

## Business Problem

Real estate teams often receive enquiries from multiple channels such as Domain, REA, agency websites, Facebook, Instagram, and referrals.

Not every lead has the same value or urgency. Some leads are ready to inspect or apply immediately, while others are only browsing.

Without a scoring workflow, agents may treat all enquiries equally and miss high-intent leads.

## Solution

This project creates a rule-based CRM lead scoring workflow.

Each lead receives:

- Lead score
- Priority level: High, Medium, or Low
- Recommended follow-up action

## Synthetic Dataset

The synthetic CRM dataset includes the following columns:

- lead_id
- created_date
- name
- channel
- lead_type
- suburb
- budget
- property_type
- timeline
- inspection_requested
- pre_approved
- message

## Lead Scoring Logic

The lead score is calculated using the following weighted rule:

```text
Lead Score =
0.30 * timeline_score
+ 0.25 * budget_score
+ 0.20 * inspection_score
+ 0.15 * pre_approval_score
+ 0.10 * location_score