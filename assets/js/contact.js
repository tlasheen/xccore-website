/* XC Core website: the contact form's extras (2026-12-15). Without this
   script the form still posts to Web3Forms and lands on the "sent" page.
   With it: a minimum time on the page before sending, the subject named
   by the topic, the Support fields left out of a plain message, and the
   answer shown in place, in the page's language. Nothing is stored or
   logged here; no cookies. */
(function () {
  "use strict";
  var form = document.getElementById("contact-form");
  if (!form || !window.fetch || !window.FormData) return;

  var opened = Date.now();
  var MIN_MS = 4000; // a person takes longer than this to write anything
  var status = form.querySelector(".form-status");
  var button = form.querySelector('button[type="submit"]');
  var label = button.textContent;

  function say(text, ok) {
    status.textContent = text;
    status.className = "form-status " + (ok ? "ok" : "error");
    status.hidden = false;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var data = new FormData(form);
    // The hidden box ticked: a robot. Look done, send nothing.
    if (data.get("botcheck")) {
      form.reset();
      say(form.dataset.ok, true);
      return;
    }
    if (Date.now() - opened < MIN_MS) {
      say(form.dataset.fast, false);
      return;
    }
    if (!data.get("access_key")) {
      say(form.dataset.nokey, false);
      return;
    }
    var topic = data.get("topic") || "Contact";
    // "XC Core contact" or "XC Core support" ("(AR)" added on the Arabic page).
    data.set("subject", form.dataset.subject.replace("%s", topic.toLowerCase()));
    data.delete("redirect");
    data.delete("botcheck");
    if (topic !== "Support") {
      data.delete("device");
      data.delete("app_version");
      data.delete("what_happened");
    }
    button.disabled = true;
    button.textContent = form.dataset.sending;
    fetch(form.action, {
      method: "POST",
      headers: { Accept: "application/json" },
      body: data,
      credentials: "omit",
      referrerPolicy: "no-referrer"
    })
      .then(function (r) {
        return r.json().then(function (j) {
          return r.ok && j && j.success;
        });
      })
      .catch(function () {
        return false;
      })
      .then(function (sent) {
        button.disabled = false;
        button.textContent = label;
        if (sent) {
          form.reset();
          opened = Date.now();
        }
        say(sent ? form.dataset.ok : form.dataset.error, sent);
      });
  });
})();
