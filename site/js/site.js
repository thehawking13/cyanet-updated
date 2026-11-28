(function(){
  var root=document.documentElement;
  function safe(fn){try{return fn()}catch(e){}}

  // theme switch: remembers the choice, otherwise follows the device
  var tb=document.getElementById('theme-toggle');
  function setTheme(t,save){
    root.setAttribute('data-theme',t);
    if(tb){tb.setAttribute('aria-pressed',t==='light');tb.setAttribute('aria-label',t==='light'?'Switch to dark mode':'Switch to light mode')}
    if(save)safe(function(){localStorage.setItem('cyanet-theme',t)});
  }
  if(tb){
    setTheme(root.getAttribute('data-theme')||'dark',false);
    tb.addEventListener('click',function(){setTheme(root.getAttribute('data-theme')==='light'?'dark':'light',true)});
  }

  // mobile menu
  var mb=document.getElementById('menu-btn'),nav=document.getElementById('nav');
  if(mb&&nav){
    function close(){nav.classList.remove('open');mb.setAttribute('aria-expanded','false');mb.querySelector('span').textContent='Menu'}
    mb.addEventListener('click',function(){
      var open=nav.classList.toggle('open');mb.setAttribute('aria-expanded',open);mb.querySelector('span').textContent=open?'Close':'Menu';
    });
    nav.addEventListener('click',function(e){if(e.target.closest('a'))close()});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){close();mb.focus()}});
  }

  // add Cluminati to calendar (11 Dec 2026, 8 pm IST = 14:30 UTC, 48 hours)
  var cal=document.getElementById('add-cal');
  if(cal){
    cal.addEventListener('click',function(){
      var ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Cyanet//Cluminati//EN','BEGIN:VEVENT','UID:cluminati-v1-0@cyanet.org','DTSTAMP:20261127T000000Z','DTSTART:20261211T143000Z','DTEND:20261213T143000Z','SUMMARY:Cluminati v1.0','LOCATION:Online','DESCRIPTION:Cyanet\'s cryptic hunt and capture-the-flag. Details: https://cluminati.xyz','URL:https://cluminati.xyz','END:VEVENT','END:VCALENDAR'].join('\r\n');
      var url=URL.createObjectURL(new Blob([ics],{type:'text/calendar'})),a=document.createElement('a');
      a.href=url;a.download='cluminati-v1.ics';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(url)},1000);
      var s=document.getElementById('cal-status');if(s)s.textContent='Calendar file downloaded.';
    });
  }

  // contact form: checks the fields, then opens the visitor's email app
  var f=document.getElementById('contact-form');
  if(f){
    var TO='cyanet.official@gmail.com',note=document.getElementById('form-note');
    function check(i){
      var v=i.value.trim(),m='';
      if(!v)m=i.dataset.msg;
      else if(i.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))m='Enter an email address like name@example.com.';
      var p=i.closest('.field');p.classList.toggle('invalid',!!m);p.querySelector('.err').textContent=m;
      m?i.setAttribute('aria-invalid','true'):i.removeAttribute('aria-invalid');return m;
    }
    var fields=[].slice.call(f.querySelectorAll('[required]'));
    fields.forEach(function(i){i.addEventListener('blur',function(){check(i)});i.addEventListener('input',function(){if(i.closest('.field').classList.contains('invalid'))check(i)})});
    f.addEventListener('submit',function(e){
      e.preventDefault();var first=null;
      fields.forEach(function(i){if(check(i)&&!first)first=i});
      if(first){first.focus();return}
      var d=function(id){return f.elements[id].value.trim()};
      var body='Name: '+d('name')+'\nEmail: '+d('email')+'\nTopic: '+d('topic')+'\n\n'+d('message');
      note.hidden=false;
      note.innerHTML='Your email app should open with the message ready to send. If nothing happens, email us at <a href="mailto:'+TO+'">'+TO+'</a> or use the copy button.';
      window.location.href='mailto:'+TO+'?subject='+encodeURIComponent('[Cyanet] '+d('topic')+' from '+d('name'))+'&body='+encodeURIComponent(body);
    });
  }
  var cp=document.getElementById('copy-email');
  if(cp){cp.addEventListener('click',function(){
    var t='cyanet.official@gmail.com',s=document.getElementById('copy-status');
    function done(ok){s.textContent=ok?'Email address copied.':'Copy failed. Select and copy it by hand: '+t}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){done(true)},function(){done(false)})}else{done(false)}
  })}
})();
