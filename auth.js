/**
 * SENTRA AI — Auth Guard + Session Utilities
 * Include this script at the TOP of every protected page (before Alpine/body).
 * It runs synchronously so the page never flashes before redirect.
 */
(function () {
  // Read session from either storage (localStorage = remember me, sessionStorage = session only)
  function getSession() {
    try {
      const ls = localStorage.getItem('sentra_auth');
      if (ls) return JSON.parse(ls);
      const ss = sessionStorage.getItem('sentra_auth');
      if (ss) return JSON.parse(ss);
    } catch (e) {}
    return null;
  }

  var session = getSession();

  if (!session) {
    // Not authenticated — redirect to login immediately, no flash
    window.location.replace('login.html');
    // Stop further script execution so the page doesn't render
    document.addEventListener('DOMContentLoaded', function () {
      document.body.style.display = 'none';
    });
  } else {
    // Expose session globally so Alpine components can read it
    window.SENTRA_SESSION = session;
  }
})();

/**
 * Call this to log out from any page.
 */
function sentraLogout() {
  localStorage.removeItem('sentra_auth');
  sessionStorage.removeItem('sentra_auth');
  window.location.replace('login.html');
}
