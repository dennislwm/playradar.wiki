---
title: WordPress
type: platform
created: 2026-10-25
last_updated: 2026-10-25
related: ["[[Playradar]]"]
sources: ["https://developer.wordpress.org/rest-api/", "https://wordpress.org/about/", "https://developer.wordpress.org/advanced-administration/security/application-passwords/"]
radar_quadrant: Platforms
radar_ring: Trial
radar_position: inner
---

# WordPress

WordPress is an [open source publishing platform][about] built on PHP and MariaDB, released under the GPL version 2 or later and started in 2003. It lets people who are not developers create and update a website through an admin console.

## The Problem It Addresses

A church, club or small organisation needs a website that volunteers can edit without a developer. WordPress provides the editing console, page and media management, and a plugin system, so the site owner changes content day to day without touching code. The same console becomes a bottleneck when an administrator has repetitive work, such as preparing and uploading dozens of images for each weekly bulletin.

## Programmatic Access

The [WordPress REST API][rest-api] exposes site content as JSON, including posts, pages and media. Access follows the site's existing permissions: public content is generally readable, while private content and user data require authentication.

For scripts, [Application Passwords][app-passwords] give each application its own revocable credential tied to a user account. They arrived in WordPress 5.6 in December 2020, are shown only once at creation, cannot be used to log in to the admin console, and authenticate REST requests with HTTP Basic authentication over HTTPS.

Together these let an administrator's helper script compress images locally and upload them to the media library without opening the admin console, which reduces the time and effort of each publishing cycle.

## Operating Considerations

A change made on a live WordPress site is visible to every visitor immediately, and the site's behaviour depends on the installed plugins and settings as well as on any scripts that call it. A separate development deployment, plus a record of how it differs from live, is the way to test code changes safely before they reach the live site.

## Radar Assessment

WordPress sits in the **Trial** ring of the **Platforms** quadrant, at inner position. The operator runs a production church website on WordPress and has used its REST API with an Application Password from admin helper scripts to upload compressed images, which meets the first-person production use required for Trial. The ring stops short of Adopt because that use is confined to one site and one automation path, and because no development deployment or dev-versus-live comparison exists yet to make changes safe. Inner position reflects the platform's maturity and the working upload path already in use.

## References

[about]: https://wordpress.org/about/
[rest-api]: https://developer.wordpress.org/rest-api/
[app-passwords]: https://developer.wordpress.org/advanced-administration/security/application-passwords/
