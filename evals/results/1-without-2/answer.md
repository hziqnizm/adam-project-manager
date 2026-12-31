Your project folder is empty, so we're starting fresh. Before I write code, here is the plan I'd suggest.

**Recommendation: a mobile-friendly web app.** Members open a link on their phone, so there's no app store approval or separate iOS and Android builds. I'd use Next.js with Supabase for the database and logins.

**First version**
- Members sign in and see a day view of courts and time slots
- They book a free slot or cancel their own booking
- The database blocks two people from booking the same court at the same time
- An admin can manage courts, block slots (training, tournaments) and cancel any booking

Payments, recurring bookings, waiting lists and reminders can come later.

**What I need from you**
1. **Courts:** Does your club control the courts, or rent them from a sports hall? If you rent, this app would track who is playing in your rented slots, and it wouldn't reserve anything with the hall.
2. **Size:** Roughly how many courts and members, and what are the opening hours?
3. **Booking rules:** How long is a slot, how far ahead can people book, and is there a limit per person? Is a booking made by one person, or do players join a session until it's full?
4. **Payment:** Is it free for members, paid outside the app (cash or bank transfer), or does it need to be paid in the app?
5. **Platform:** Is a web app fine, or do you need it in the App Store or Play Store?

Short answers are fine. If you'd rather I just start, I'll assume a web app, club-controlled courts, 1-hour slots, one person per booking, booking up to 7 days ahead, a limit of 2 upcoming bookings per person and no in-app payment. I'd make the numbers easy to change.
