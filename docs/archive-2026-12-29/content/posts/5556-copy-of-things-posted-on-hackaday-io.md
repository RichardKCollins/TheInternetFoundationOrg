---
title: "Copy of Things posted on HackaDay.IO about Low Cost Time-of-Flight Gravimeters"
date: "2022-08-14T06:45:45"
date_gmt: "2022-08-14T06:45:45"
modified: "2022-08-14T07:10:12"
modified_gmt: "2022-08-14T07:10:12"
slug: "copy-of-things-posted-on-hackaday-io"
original_url: "https://theinternetfoundation.net/?p=5556"
wp_type: post
wp_id: 5556
author: "Richard K Collins"
status: "publish"
categories:
  - "Electromagnetic Gravitational Field"
  - "Gravitational Engineering"
  - "Sun Moon Vector Tidal Signal"
tags: []
comment_status: "open"
original_html_body: "5556-copy-of-things-posted-on-hackaday-io.html"
exact_body: "the published HTML body is kept unchanged in 5556-copy-of-things-posted-on-hackaday-io.html and repeated verbatim below"
---

# Copy of Things posted on HackaDay.IO about Low Cost Time-of-Flight Gravimeters

## Published body (exact HTML as returned by the WordPress REST API, interface markup included)

```html
<p><strong>Low Cost, Time-of-Flight Gravimeter Arrays</strong></p>
<p><a href="https://hackaday.io/project/164550-low-cost-time-of-flight-gravimeter-arrays">https://hackaday.io/project/164550-low-cost-time-of-flight-gravimeter-arrays</a></p>
<hr />
<p><strong>More information posted at ResearchGate on 3 axis gravimeters</strong><br />
RichardCollins • 07/19/2022 at 17:15 • 0 comments</p>
<p style="padding-left: 40px;">My main &#8220;job&#8221; is the Internet Foundation, so I am constantly monitoring global issues, methods and activities on the Internet. But I have a heart for research groups and gravitational noise detector arrays. A group of people started following me on ResearchGate.</p>
<p style="padding-left: 40px;">Just so you can see what others are doing with gravitational sensors &#8220;for real&#8221;, here is a link to my notes on ResearchGate titled</p>
<p style="padding-left: 40px;">Solar System Gravimetry and Gravitational Engineering<br />
<a href="https://www.researchgate.net/project/Solar-System-Gravimetry-and-Gravitational-Engineering">https://www.researchgate.net/project/Solar-System-Gravimetry-and-Gravitational-Engineering</a></p>
<hr />
<p><strong>Piezoelectric film and fiber, Three Axis, High Sampling Rate Gravimeters for Imaging Arrays</strong><br />
RichardCollins • 02/24/2022 at 00:32 • 1 comment</p>
<p style="padding-left: 40px;">I have not posted updates here for a while, but I work on this continually. The latest possible technology that I will be trying to adapt is related to piezoelectric films and piezoelectric fibers. I have seen several efforts to use piezo disks, but not these films. As I am reading the history of these materials and devices, particularly polyvinyliden fluoride polymers &#8211; <a href="https://en.wikipedia.org/wiki/Polyvinylidene_fluoride">https://en.wikipedia.org/wiki/Polyvinylidene_fluoride</a> it goes back about 50 years.</p>
<p style="padding-left: 40px;">There are many related topics that make this messy, and lots of people grabbing after money. Too much marketing and high priced things.</p>
<p style="padding-left: 40px;">&#8220;piezo film&#8221;, &#8220;piezoelectric film&#8221;, &#8220;PVDF film&#8221;, &#8220;PVDF energy harvesting&#8221;, &#8220;piezoelectric energy harvesters&#8221;, &#8220;piezoelectric nanogenerators&#8221;, &#8220;piezoelectric polymers&#8221;, and many more.</p>
<p style="padding-left: 40px;">(&#8220;piezoelectric film&#8221; OR &#8220;piezo film&#8221;) (&#8220;gravimeter&#8221; OR &#8220;accelerometer&#8221;) has close to 60,000 entry points. Many of them false leads or hype.</p>
<p style="padding-left: 40px;">These films, mounted along X Y Z axes with some fairly simple electronics for interface &#8211; plus some sophisticated algorithms for noise classification, management and reporting &#8211; should be able to beat the MEMS gravimeters (hyped up MEMS accelerometers sensitive enough to track the sun and moon, and &#8211; at high time of flight sampling rates &#8211; all kinds of imagine of masses. My target is to map the interior of the moon, but lots of things found looking for how to do it.</p>
<p style="padding-left: 40px;">The main reason I am excited about these films is they can support up to Gsps (samples per second) or GHz data streams for time of flight. The key issue I realized many years ago is the need to use time of flight (gravity has exactly the same speed as light) for locating, characterizing and calibrating sources. Once a source of gravitational (or electromagnetic) &#8220;noise&#8221; has been identified, it is no longer &#8220;noise&#8221; but a &#8220;signal&#8221; that can be used as a reference source. Since the natural thing it so find the strong noises first, that means many earth and solar system gravitational reference sources. The strongest is NOT earthquakes. But rather atmospheric density fluctuations and flows. The reason they are &#8220;good&#8221; sources, is they can be independently verified by lidar and many 3D imaging methods now. Same with ocean waves and currents. And subsurface imaging of seismic waves.</p>
<p style="padding-left: 40px;">I have been learning how to design chips and PCBs. How to order and manufacture test devices. I have always known the data engineering and statistical side of the problem.</p>
<p style="padding-left: 40px;">I measured the speed of gravity about 20 years ago. I hope to get a device that any kid in high school or college or on their own, can build and use with readily available tools. I have many of Arduino type processors, Raspberry Pi, Jetson, Ryzen and Intel devices for the data handling. 95 % of the problem is collecting and processing the data streams.</p>
<p style="padding-left: 40px;">&#8220;It is not hard, just tedious&#8221;. I don&#8217;t know how much 7312347343*434388234377234 might be, but it is not hard to get an exact answer &#8211; just tedious to work out by hand. This problem is now &#8220;gravitational engineering&#8221;. Nothing really much unknown, just tedious working out of tedious details.</p>
<hr />
<p><strong>Gravitational Sensor Requirements and Applications, Magnetic Flux Quantum</strong><br />
RichardCollins • 01/08/2021 at 15:31 • 0 comments</p>
<p style="padding-left: 40px;">I have spent the last year going over possible technologies and methods. My criteria for the gravitational imaging network is</p>
<p style="padding-left: 40px;">Three axes : so that each sensor can determine direction. Each axis of the signal is very precise. Fitting a one dimensional signal is ambiguous. Fitting three orthogonal axes signals at once is very precise. A three axis gravimeter can be as precise or more precise than a GPS station. And you can solve for the orientation of the sensor. We are not to where someone walking around can use it like a gravitational compass, but I think in the future that will be possible. I started out just trying to track the sun an moon precisely. But in the last 17 years I have learned a few things.</p>
<p style="padding-left: 40px;">High Sampling Rate: So that arrays of sensors can correlate and solve for direction of the source. Higher data rates mean more samples and data to characterize and study the source. Higher rates over time mean a wide range of single pixel and super-resolution and correlation techniques can be applied.</p>
<p style="padding-left: 40px;">Arrays: From the beginning, I knew that the current sensors are crude, and the gravitational signals are mixed in with magnetic, thermal, seismic, acoustic, and many sources of noise. But even though the signals move at the speed of light and gravity at a million samples per second, each microsecond sample is 299.8 meters. At a Giga samples per second that is 0.2998 meters or 29.98 centimeters.</p>
<p style="padding-left: 40px;">I spent much of the last couple of decades trying to find sensors that are sensitive to gravity, to magnetic and electromagnetic fields. My intention is to then correlate to global &#8220;magnetic&#8221; and &#8220;electric&#8221; and &#8220;acoustic&#8221; and &#8220;gravitational&#8221; and &#8220;thermal&#8221; sensor networks and then use statistical methods to sort out and calibrate all the signals. Most of the noise is a mixture of radiation field (particularly thermal radiation), low frequency magnetic and electric, and many many natural and man made sources of electromagnetic noise. The movements of air (remember we are looking at things at Msps and Gsps so all the acoustic and ultrasonic events and air movements are there in principle.</p>
<p style="padding-left: 40px;">An earthquake is not an instantaneous explosion. Rather it is the movement of mass in one area that causes movement to spread out in a pretty well known, and &#8220;model-able&#8221; way. The surface waves are fairly obvious. Cubic voxels that only held air get filled with soil and rock and water. Later they get filled with air again. Those seismic surface waves and interior wave are tracked precisely by thousands of sensitive and daily more integrated sensor networks. So the gravitational potential changes with time can be calculated. That travels out at the speed of light, and the signal gradient (the acceleration field) at sensor locations is reliable and can be used to learn more about the mass distributions, speeds and volumes and locations.</p>
<p style="padding-left: 40px;">The electron is a wonderful tool. It has electric charge so it responds to electric fields, It has magnetic moment so that it responds to changing magnetic fields and gradients. It has mass, so it responds to change in the gravitational potential and its gradients. I have come to treat the gravitational and electromagnetic fields as one field. And I can use the properties and behaviors of electrons to sort out and quantify the contributions from each field to motions and orientations of single electrons, and groups of electrons. The atoms and molecules and particles and gluons and states of matter and the vacuum are there as a backdrop.</p>
<p style="padding-left: 40px;">I am spending more and more time looking at and organizing information related to &#8220;single electron&#8221; and &#8220;single photon&#8221; devices. These seem rather wonderful that people are getting down to that level of precisions. But I finally understood where to put the &#8220;magnetic flux quantum&#8221;.</p>
<p style="padding-left: 40px;">If you ask, what is the energy of a photon whose frequency is 1 Hertz, in electron Volts, you get your answer by multiplying by Planck&#8217;s Constant, then dividing by the elementary charge. That is 6.62607015 x 10^-34 Joules/Hertz time 1 Hertz divided by 1.602176634 x 10^-19 Joules/ElectronVolt to get 2 times 2.067833848 x 10^-15 ElectronVolts.</p>
<p style="padding-left: 40px;">I wrote it this way because h/e is the energy of a 1 Hertz photon. And that is twice the numeric value for the magnetic flux quantum. So you can think of a 1 Hertz photon as a pair of bound magnetic flux quantums at least in terms of the energy the photon carries. Now this is not perfect, but a good way for me to thing about the energy density and flows associated with the gravitational field and electromagnetic field. I like the magnetic flux quantum as a unit of energy, because most of the sensors for gravity are down in the nano, pico, femto, atto and smaller scales. nano meters per second squared for sun and moon signals on the earths surface. Pico and femto meters per second squared for earthquakes and tracking planets. and find details of parcels of air or currents and waves in oceans.</p>
<p style="padding-left: 40px;">I am probably going to run out of space on Hackaday.io It is hard for me to work where I control the colors and layouts.</p>
<hr />
<p><strong>Low Cost Gravimeter Video 1 &#8211; My first interference picture and thoughts​</strong><br />
05/01/2019 at 11:31 • 0 comments</p>
<p style="padding-left: 40px;">Here is a video of my first interference ring. It is a 10 for $4.99 mini laser diode at 650 nm, two AA batteries taped together with a brass nail taped on one end and the laser diode wires to the +/- on the other end. The diode is laying on a book. I have two 2&#8243; round mirrors (50 for $10.99). The laser hits the edge of the first one, bounced back and hits the one closer to the laser, then goes off and hits a piece of white paper about a foot away, The two mirrors are about 5 cm apart. I have a $39.99 1600x1200x30 fps Crosstour sports cam that can be plugged in as a webcam, sitting a few inches from the screen. The first dark ring is about 1 centimeter (cm) across. I am using APowerSoft Screen Pro to record the video. [ For the next video, I have Javascript/html program that I wrote to read the camera frames and collect statistics, display various pictures of the camera stream, and try to determine what all this wonderful data can be used for. I have to try to use if for monitoring the pendulum, but I just love the statistics for their own right.]</p>
<p style="padding-left: 40px;">Oh, I have four 1 inch round magnets for a dollar, and a pack of 12 for a dollar half inch paper binding clips. I clip the clip on the mirror, squeeze the wires and remove them, stick the mirror and clip on the magnet. My table happens to be a wrought iron outdoor table so they stick, but they are heavy enough to sit on a table. I had to learn to touch the mirror and only move the magnets carefully. I will measure the angles and restrictions for getting this image because it took me a couple of hours to wrap my head around what it was doing. Finally, I have a stack of sticky notes blocking the laser beams from hitting the screen, so the camera is not washed out. The lights are out, except for the computer screens. Looking forward to seeing what I can do with the data stream. Will put a picture and diagram. Will record some data and play a bit. I have other things I am doing, but will try to do more later today or tonight.</p>
<p style="padding-left: 40px;">Low Cost Gravimeter Video 1 My first interference picture and my thoughts<br />
274 views May 1, 2019<br />
<a href="https://youtu.be/MlOMWAa6jik">https://youtu.be/MlOMWAa6jik</a></p>
<hr />
<p><strong>Finally a foothold to: What is gravity? &#8211; Draft</strong><br />
04/29/2019 at 00:30 • 0 comments</p>
<p style="padding-left: 40px;">What tiny particle with MassY makes up an ideal gas at ordinary temperatures where the average speed is the speed of light?</p>
<p style="padding-left: 40px;">In gases, hydrogen is faster than oxygen. An electron is way faster than hydrogen but nowhere near the speed of light. If you have done this yourself, you know how complicated it is to choose a relation between kT and the kinetic energy. For some reason, I tried simply, kT = MassY * C^2 for zero Celsius, which is 273.15 Kelvin.</p>
<p style="padding-left: 40px;">MassY = BoltzmannsConstant * 273.15/ SpeedOfLight^2</p>
<p style="padding-left: 40px;">MassY = 4.196072E-38 kg</p>
<p style="padding-left: 40px;">So I have a particle that moves at the speed of light, interacts with electrons of the same force as gravity, and can coexist with ordinary matter. On average this &#8220;particle&#8221; has about one 20 milionth the mass of an electron.</p>
<p style="padding-left: 40px;">So I know there is a sea of something, that acts in many ways like an ideal gas of tiny particles much smaller than the electron. It is in equilibrium with matter and the electromagnetic field .</p>
<p style="padding-left: 40px;">The energy density of the gravitational field is given by g^2/(8*pi*G) and for g = 9.80665 m/s2 has a value of 5.733E10 Joules/m3. The magnetic energy density is B^2/*2*MagneticConstant) so the equivalent magnetic field would be 380.12 Tesla, and g and B would be related</p>
<p style="padding-left: 40px;">B = g * [ 38.70832 Tesla/(m/s2) ]</p>
<p style="padding-left: 40px;">The energy density divided by c^2 gives the mass density. = 6.379618E-7 kg/m3</p>
<p style="padding-left: 40px;">times the molar volume (22.413962E-3 moles/m3, reduces that to one mole, assuming an ideal gas</p>
<p style="padding-left: 40px;">= 1.4299253E-8 kg/mole</p>
<p style="padding-left: 40px;">divide by Avagodro&#8217;s number to get mass of the particle</p>
<p style="padding-left: 40px;">= 2.3743044 E-32 kg = ElectronMass/38.36654</p>
<p style="padding-left: 40px;">So we are in the general ball park, but still do not know the mechanism.</p>
<p style="padding-left: 40px;">My impression is this could be electromagnetic, and for most particles their electric and magnetic properties are effectively cancelled by interaction with close particles. It seems to be mostly the electrons that are affected in the receiving body. So rare emissions, electron reception, and photon and electron exchange. Quite complex, no wonder.</p>
<p style="padding-left: 40px;">Richard Collins, The Internet Foundation</p>
<hr />
<p><strong>More Measurement and positioning techniques at sub-nanometer resolution</strong><br />
04/21/2019 at 22:27 • 0 comments</p>
<p style="padding-left: 40px;">I am reviewing laser measurement techniques at nanometer resolution. I need to go beyond that, but wanted to be sure I have a good foundation. This article is helpful:</p>
<p style="padding-left: 40px;">&#8220;A review of nanometer resolution position sensors: Operation and performance&#8221;<br />
Andrew J. Fleming at</p>
<p style="padding-left: 40px;"><a href="https://pdfs.semanticscholar.org/a4e5/72ca05d17881c875767f6fd848a222365390.pdf">https://pdfs.semanticscholar.org/a4e5/72ca05d17881c875767f6fd848a222365390.pdf</a></p>
<p style="padding-left: 40px;">It includes many low cost methods, and encourages the use of statistical measures that cannot be gamed or spun for marketing purposes. My interest is on the &#8220;interferometer&#8221; and &#8220;encoder&#8221; categories, since the sensors need to be insensitive to magnet fields. When he wrote this in 2013, the sampling rate was in the kilosamples per second (ksps) range. Now the same methods can use Msps and Gsps low cost solutions.</p>
<p style="padding-left: 40px;">[ &#8220;capacitive positions sensors&#8221; &#8220;nanometer&#8221; ] and [ non contact &#8220;atomic force&#8221; &#8220;nanometer&#8221; ] yield many useful efforts, but much reported is heavy on potential markets and dreams, then practical low cost commodity sensors you and I can use.</p>
<p style="padding-left: 40px;">I definitely need to look more at piezo devices and linear motors. If my pendulum starts to swing I need to get out of the way, then track closer and closer as it settles down.</p>
<p style="padding-left: 40px;">A LOT of these things are the end result of people pushing older amplifier and ADC technologies, and they are about a thousand times more expensive than the new ones. But I cannot ignore anything. I wish there were a way to help all the older instrument makers to upgrade. There are still a lot of older instruments that do not use embedded processors, data sharing, modeling or statistics at all.</p>
<p style="padding-left: 40px;">This one at <a href="http://www.lionprecision.com/capacitive-sensors/">http://www.lionprecision.com/capacitive-sensors/</a> seems well reasoned and helpful, but one glance at the photos, and I know it is well beyond my meager budget. They do mention &#8220;Simple capacitive sensors, such as those used in inexpensive proximity switches or elevator touch switches, are simple devices and in their most basic form could be designed in a high school electronics class. &#8220;, so I am going to be reading &#8220;Capacitive Sensor Operation and Optimization (How Capacitive Sensors Work and How to Use Them Effectively)&#8221; at <a href="http://www.lionprecision.com/tech-library/technotes/cap-0020-sensor-theory.html">http://www.lionprecision.com/tech-library/technotes/cap-0020-sensor-theory.html</a> to learn from a master craftsman.</p>
<p style="padding-left: 40px;">Got to run. I am reading so much my sight keeps going out. Wish I had some help.</p>
<hr />
<p><strong>Monitoring still smaller masses for a gravimeter &#8211; atoms, electrons, photons</strong><br />
04/21/2019 at 20:20 • 0 comments</p>
<p style="padding-left: 40px;">The mass of the object being monitored keeps shrinking. The old seismometers had big masses on a spring, or supported by a wire and able to swing. But as electronic techniques make the measurement of position faster, smaller and more precise, the big masses are stil useful.</p>
<p style="padding-left: 40px;">That is why I am trying to instrument a simple pendulum with precise sensors.</p>
<p style="padding-left: 40px;">But follow the thought all the way down.</p>
<p style="padding-left: 40px;">The &#8220;atom interferometers&#8221; make use of the fact that the wavelength for a particle is h/mv, where h is Planck&#8217;s constant , m is the mass of the particle, and v is the velocity of the particle. The larger the mass of the particle being used, the smaller the wavelength.</p>
<p style="padding-left: 40px;">h = 6.626070040E-34 Joules/Hertz</p>
<p style="padding-left: 40px;">But other than some experiments with atom interferometer chips, the cost and complexity of the &#8220;atom&#8221; methods seems difficult to implement. I will keep looking, but will it is hard to find something I can adapt during this short period of this contest. Oh, most of the &#8220;quantum&#8221; experiments with Bose Einstein condensates, including some superconducting configurations can be treated as simple atom methods.</p>
<p style="padding-left: 40px;">My note here goes to still smaller particles, the electrons. These are used in large quantities in our current (pun intended) devices. We store them in our capacitors, move them from place to place, modulate them, and find them generally fairly useful</p>
<p style="padding-left: 40px;">But we have not (so far as I have found yet) used the fact they have mass that is sensitive to gravitational potential (time dilation effects), and gravitational potential gradients (acceleration and velocity effects). The atom interferometers make use of well studied internal states of atoms and molecules to manipulate and monitor them for use in sensing. But there are very very specific interactions of electrons that can as well.</p>
<p style="padding-left: 40px;">I do not like the term &#8220;spin spin&#8221;, because it doesn&#8217;t tell me what is happening or what I can do with it. I like the term &#8220;permanent magnetic dipole interaction&#8221;. I will put up with &#8220;hyperfine interaction&#8221; when it is applied to interactions of magnetic dipoles, magnetic quadupoles or any combination of Schrodinger states of atoms, molecules or particles. If it can be represented as a &#8220;particle&#8221; whose field has multipoles, and these interact, I would say &#8220;multipole interactions&#8221;.</p>
<p style="padding-left: 40px;">So I am looking at all the electron magnetic dipole interactions to see which phenomena might be &#8220;hacked&#8221; to make a low cost, small, precise gravimeter.</p>
<p style="padding-left: 40px;">One magnetic dipole interaction I have used for a long time is electron-electron magnetic dipole binding, where two electrons bind magnetically to form a stable pair. I think that is the basis of supeconductivity generally, but I am trying to stay on track to solve this gravimeter problem in time. I am pretty sure the same thing is going on with proton-proton magnetic dipole binding in neutron stars and everyday nuclei here on earth. I use magnetic dipole binding to estimate nuclear reactions where particles with permanent magnetic dipoles bind with nuclear energies. Sorry, just reminding myself of all the pathways I have investigated over the years. I want one to help me here.</p>
<p style="padding-left: 40px;">So in a radio receiver, the fluctuations in the voltage of the electrons in a capacitor are related to &#8220;kT&#8221;. But part of that signal is gravity, part is the earth&#8217;s magnetic field, part seismic, part human noise, and part kinetic fluctuations and phonons in the parts. We distinguish &#8220;kT&#8221; in resistors, but it is just the same mix of signals coming through the potentials affecting particular devices in our circuits called resistors. I tried to use a &#8220;kT&#8221; sensor (Johnson noise) sensor recently, but so far inconclusive, because you have to measure &#8220;everything&#8221; to sort out the source of the noise.</p>
<p style="padding-left: 40px;">So, in parallel, I am gathering data from magnetometer arrays, seismometer arrays, gravimeter arrays, VLF ELF ULF and all frequencies of electromagnetic sources, power system noise &#8212; any signal that is coming in from anywhere to affect the pendulum, and the electronics.</p>
<p style="padding-left: 40px;">So, perhaps, my &#8220;pendulum&#8221; is any oscillator. Maybe electrons in a capacitor, or the specific collection of electrons in a resistor. Or electrons in a coil. It has to be big and unique enough to track with current (pun intended) technology, but low cost and easy to adapt.</p>
<p style="padding-left: 40px;">I am not forgetting photons in ring lasers either. The Sagnac effect is very useful. It is just so expensive still. I will check if anyone has hacked the fiber ring laser interferometer for gravimetry. Maybe I need to check rotation as well. 🙂</p>
<p style="padding-left: 40px;">Sorry for all the speciallized terms. But that is how people keep track of the phenomena and capabilities of these kinds of devices and processes.</p>
<p style="padding-left: 40px;">So sorting out all the possibilities and how things work, is helpful. I just hope I can focus to get this particular device working soon.</p>
<hr />
<p><strong>Trying Optical Feedback Interferometer/Interference Sensors</strong><br />
04/21/2019 at 19:33 • 0 comments</p>
<p style="padding-left: 40px;">Ben Krasnow has uncovered a simple method for laser measurement. It will take some effort to convert it to a convenient tool, but he gave enough instructions to do that. Here is his video:</p>
<p style="padding-left: 40px;"><a href="https://www.youtube.com/watch?v=MUdro-6u2Zg">https://www.youtube.com/watch?v=MUdro-6u2Zg</a> &#8211; &#8220;Laser diode self-mixing: Range-finding and sub-micron vibration measurement.&#8221;</p>
<p style="padding-left: 40px;">He found some laser diodes that have an integrated &#8220;internal monitor photodiode&#8221; with feedback. The feedback signal is what he is tracking. You get &#8220;interference&#8221; because the reflected wave timing matches the timing of the outgoing wave. So you should be able to get the same effect with an on purpose emitter and receiver pair.</p>
<p style="padding-left: 40px;">I checked just now, and I think this &#8220;Self-mixing laser diode vibrometer December 2002&#8221; at <a href="https://www.researchgate.net/publication/228874101_Self-mixing_laser_diode_vibrometer">https://www.researchgate.net/publication/228874101_Self-mixing_laser_diode_vibrometer</a> is the same approach.</p>
<p style="padding-left: 40px;">Looking more deeply, this paper 2004 &#8220;Self-Mixing Laser Diode Velocimetry: Application to Vibration and Velocity Measurement&#8221; by Lorenzo Scalise, Yanguang Yu, Guido Giuliani at <a href="http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.474.4663&amp;rep=rep1&amp;type=pdf">http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.474.4663&amp;rep=rep1&amp;type=pdf</a> explains &#8220;</p>
<p style="padding-left: 40px;">&#8220;Laser Doppler velocimetry and laser Doppler vibrometry are well-known measurement techniques widely used for the precise remote measurement of the velocity of fluids, and for accurate measurement of the displacement, velocity and acceleration of solid objects. With these types of instruments, it is possible to measure the velocity and displacement of the target surface, simply by using a light beam.&#8221;</p>
<p style="padding-left: 40px;">So there is a rich source of useful techniques &#8211; once you know to google &#8220;velocimetry&#8221; &#8220;laser&#8221; and &#8220;internal monitor photodiode&#8221;.</p>
<p style="padding-left: 40px;">Still further checking find &#8220;Microcantilever Displacement Measurement Using a Mechanically Modulated Optical Feedback Interferometer&#8221; at <a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4970047/">https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4970047/</a> By 2016 they have broadened the concept from piezo to cantilever, and cleared up that it is an optical feedback loop.</p>
<p style="padding-left: 40px;">Finally, &#8220;Optical feedback interferometry&#8221; today has over 10,000 results for the exact phrase.</p>
<p style="padding-left: 40px;"><a href="https://www.google.com/search?q=&quot;Optical+feedback+interferometry&quot;">https://www.google.com/search?q=&#8221;Optical+feedback+interferometry&#8221;</a></p>
<p style="padding-left: 40px;">Now to find one to adapt to my problem and move on. I just need a data stream.</p>
<hr />
<p><strong>Gravitational Potential Type Detectors</strong><br />
04/11/2019 at 17:05 • 0 comments</p>
<p style="padding-left: 40px;">This project&#8217;s immediate goal is low cost acceleration field measurement and imaging techniques.</p>
<p style="padding-left: 40px;">But the gravitational potential changes the rate of clocks, nuclear and chemical processes, at the surface of the earth &#8211; particularly, because of the changing distances and orientations of the sun, moon, earth and many things on earth. These &#8220;direct potential&#8221; instruments derive from resonance measurement on the electronic and magnetic states of atoms &#8211; cesium and rubidum as a start &#8211; for use as precise atomic clocks. As such they found the that clocks do change their rate at rest because of the absolute value of the gravitational potential (the acceleration is just the gradient of this potential), and can be &#8220;inverted&#8221; to report on the potential itself.</p>
<p style="padding-left: 40px;">Mossbauer effect (very precise accounting for recoil energies during state changes in atoms and molecules with narrow linewidths) can be used to measure the gravitational redshift, which depends on an integral of the potential between two points. His innovation was to find materials where the lattice surrounding the emitting (and absorbing) atoms (molecules) could absorb the recoil energy on the timescale in which the state change occurs. That is difficult because finding and characterizing materials to have precise atomic and nuclear properties is hard for bulk materials.</p>
<p style="padding-left: 40px;">With laser tools and fast ADCs and computing, it should be possible to use a wide variety of paired emissions and absorptions where the recoil can be tracked, accounted for, and compensated for. There should be cyclotron versions and microwave plasma versions as well. I am reviewing all those methods and possibilities, and will report later, or as I have updates.</p>
<p style="padding-left: 40px;">The importance of the gravitational potential detectors, is there are broad classes of instruments and experiments being proposed, just started, or going on, sensitive enough that they need to account for (1) earth tides, (2) small variation in station location, (3) changes in the rates of atomic and molecular rates, frequencies, and energies due to the changing potential due to the sun and moon relative to the station. The earth itself is changing shape, and its potential changes are tracked by the International Center for Global Gravity Field Models (ICGEM), <a href="http://icgem.gfz-potsdam.de">http://icgem.gfz-potsdam.de</a>, along with its temporal variations.</p>
<p style="padding-left: 40px;">This last affects many Bose Einstein condensate, quantum, superfluid, plasma and nuclear experiments. I am trying to lay out the general rules, but my advice is that if you are saying &#8220;nano&#8221; and starting to whisper &#8220;pico&#8221; and &#8220;femto&#8221; and &#8220;atto&#8221;, you need to check your local gravitational potential and acceleration field &#8220;weather report&#8221;. 🙂</p>
<p style="padding-left: 40px;">Now it is a general rule of thumb, that any system that has to account for these types of changes, can invert their models for correction to become reporting nodes in a global network of sensors. Sensor monitoring the positions of the sun and moon, and the shape and gravitational events on the surface of the earth and in the solar system. So if someone&#8217;s G experiment is giving them fairly wide variation from place to place, and time to time, it might well be they have not accounted for the sun, moon and earth portions of the potential and its gradient.</p>
<p style="padding-left: 40px;">I do not know exactly how the signal is imitated and travels from where the change is made, to &#8220;direct potential&#8221; or gradient sensors. For a pendulum swinging nearby, used as a reference source, or just keeping video tracking and identification senors on poles of the nearby highway to identify them and correlate with gravity signals. Or using 3D video and imaging to get the shape of the ocean to calculate its gravity signal at your site. All of these are quite complex. Easy to do, but with noise and careful work required. The signals travel at the speed of (light and gravity) so you need to sample at rates appropriate to your needs. If you want to use a gravity array to image ocean waves, it might need to be 1 cubic centimeter. Is that possible? Before all these new technologies, and the price of sophisticated measurement dropping, I might have said it will be decades. But now maybe it will be much quicker.</p>
<hr />
<p><strong>Glasgow MEMS Gravimeter making progress</strong><br />
04/11/2019 at 01:29 • 0 comments</p>
<p style="padding-left: 40px;">This MEMS gravimeter at the University of Glasgow uses an interesting &#8220;optical shadow&#8221; detector. And they have added tilt and temperature monitoring and compensation. They still have not calibrated all three axis, nor are they doing routine sun moon calibration, but seem to be making progress.</p>
<p style="padding-left: 40px;">A High Stability Optical Shadow Sensor with Applications for Precision Accelerometers</p>
<p style="padding-left: 80px;"><a href="https://arxiv.org/pdf/1711.01253.pdf">https://arxiv.org/pdf/1711.01253.pdf</a></p>
<p style="padding-left: 80px;"><a href="https://arxiv.org/abs/1711.01253">https://arxiv.org/abs/1711.01253</a></p>
<p style="padding-left: 40px;">Field tests of a portable MEMS gravimeter</p>
<p style="padding-left: 80px;"><a href="http://eprints.gla.ac.uk/151688/1/151688.pdf">http://eprints.gla.ac.uk/151688/1/151688.pdf</a></p>
<hr />
<p><strong>MagQuest $1.2 Million Dollar Contest to Improve Global Magnetic Measurements</strong><br />
04/07/2019 at 23:19 • 0 comments</p>
<p style="padding-left: 40px;">The National Geospatial-Intelligence Agency is looking for people to find novel approaches to gathering and utilizing magnetic data in conjunction with their development and support of the World Magnetic Model (WMM). They rely heavily on ths European Space Agency &#8220;Swarm&#8221; of satellites to measure and calibrate the World Magnetic Model. But they would like to use sensor data fusion to improve and verify the space-based sensor network. So anything is fair game.</p>
<p style="padding-left: 40px;">Personally I think they should at least upgrade the existing magnetic networks with decent ADCs, continous high sensitivity monitoring arrays, and get their Internet data sharing down to current practices at least.</p>
<p style="padding-left: 40px;"><a href="https://www.magquest.com/">https://www.magquest.com/</a></p>
<p style="padding-left: 40px;">Here is what they say about the WMM: &#8220;The WMM is embedded in thousands of systems. More than a billion smartphone users depend on the WMM to point them in the right direction when they use mobile navigation apps. Drivers rely on the WMM to power the compasses in their cars. The WMM is also critical for military and commercial uses around the world. Among other applications, it supports navigation and attitude determination for submarines, satellites, and aircraft, while also informing operational logistics like the numbering of runways.&#8221;</p>
<p style="padding-left: 40px;">So they have an existing user base, but are not collecting ground truth from them apparently. If you could hack the cell phone to provide ground truth, or plug millions of low cost sensors into Internet so they can be used to constrain the solutions when they try to build their model, it will help them with their current plans. And, presumeably pay for you to continue to help them.</p>
<p style="padding-left: 40px;">But it might be that there are other ways to provide better solutions to the fundamental problems and needs of their clients. Perhaps there are better ways to solve for orientation and location using existing GPS, or by upgrading selected cell phones. Or by letting people put in local nodes to provide very precise updates on magnetic field variations. I can think of about 30 things to try. But, my main concern is they also upgrade sampling rates so whatever sensors are created or upgraded, can be used for magnetic time of flight imaging arrays.</p>
<hr />
<p><strong>Video: &#8220;Spatial Resolution of Magnetometer and Gravimeter Imaging Arrays</strong><br />
04/07/2019 at 22:44 • 0 comments</p>
<p style="padding-left: 40px;">I made a video that you might find interesting, titled &#8220;Spatial Resolution of Magnetometer and Gravimeter Imaging Arrays&#8221;. I talk about ways to hack existing gravimeters, seismometers, and magnetometers by adding sensors and ADCs so you can chop the incoming signal (light and gravity and magnetic fields are all coming in at the speed of light and gravity) in time, and use that to narrow down where the source event is in space. Using networks and correlating data from many sensors, you can narrow down which specific volume element is involved.</p>
<p style="padding-left: 40px;">I did some simple calculations to clarify my ideas, using sound cards and inexpensive ADCs as examples. I talk about localizing earthquake seismic waves, but the same considerations should apply to the magnetometer networke &#8212; IF they can sample at high enough rates to get the spatial resolution where you can begin to image and localize magnetic events.</p>
<p style="padding-left: 40px;"><a href="https://www.youtube.com/watch?v=JwNTwxgAJkM">https://www.youtube.com/watch?v=JwNTwxgAJkM</a></p>
<p><iframe loading="lazy" title="Spatial Resolution of Magnetometer and Gravimeter Imaging Networks" width="640" height="360" src="https://www.youtube.com/embed/JwNTwxgAJkM?feature=oembed" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></p>
<hr />
<p style="padding-left: 40px;"><a href="https://hackaday.io/project/164550/files">https://hackaday.io/project/164550/files</a></p>
<p>G.CAN.00.VHZ.2013.001.00.00.04.569-2013.031.23.59.54.569.diff.jpg<br />
This is a sample of what the signal looks like from the Z (vertical) axis of a broadband seismometer in Cantley Canada. Again, only a linear regression is needed. The other two axes are similar, though horizontal accelerations tend to be a bit more noisy for different reasons.<br />
JPEG Image &#8211; 89.09 kB &#8211; 08/22/2019 at 03:57</p>
<p style="padding-left: 40px;">Bandung Indonesia Sample Calibration Spreadsheet Image ba000100.ggp.png<br />
This is what the &#8220;sun moon&#8221; signal looks like from one month of minute readings from the superconducting gravimeter at Bandung Indonesia. You can see some earthquake activity (seismic jiggling of the detector). The pink is the calculated Newtonian tidal gravity. The blue is the station reading. The black is the residual which is mostly from atmospheric density variations. The R squared (R2) is 0.996357. The a and b are offset and multiplier from the linear regression. The offset is related to the level of helium. And the multiplier is related to the local (pretty consistent) Love number which your can find related to &#8220;earth tides&#8221;.<br />
Portable Network Graphics (PNG) &#8211; 209.77 kB &#8211; 08/22/2019 at 03:47</p>
<p style="padding-left: 40px;">First Interference Ring Setup.jpg<br />
This is a picture of the setup used for the &#8220;first interference ring&#8221; setup. The batteries and laser diode at the bottom, the two mirrors, the screen, camera and postit note to block the direct beam. The laser is pointing to the right edge of the farther mirror, the beam bounced back toward the bottom, hits the right edge of the mirror closest to the bottom, then boes to the right edge of the yellow postits. The scattered bean goes across the full space between the yellow postits and the camera. It is probably the front surface reflection, but I don&#8217;t know for sure yet.<br />
JPEG Image &#8211; 2.70 MB &#8211; 05/01/2019 at 13:42</p>
<p style="padding-left: 40px;">Gravimeter Images.png<br />
These are some of the images you might encounter when you are looking for analog sensors that will give you gravitimeter data streams. Laser and magnetic levitation, pyrolytic levitation, the signals and someones measurement of them. High eigenmodes of non contact atomic force cantilevers. Ocean waves and natural sources of gravitational change.<br />
Portable Network Graphics (PNG) &#8211; 740.68 kB &#8211; 04/11/2019 at 16:39</p>
<p style="padding-left: 40px;">Magnetometer and Gravimeter Networks Image 2.png<br />
These is the second diagram from the video &#8220;Spatial Resolution of Magnetometer and Gravimeter Imaging Networks&#8221;<br />
Portable Network Graphics (PNG) &#8211; 61.42 kB &#8211; 04/07/2019 at 23:00</p>
<p style="padding-left: 40px;">Magnetometer and Gravimeter Networks Image 1.png<br />
These is the first diagram from the video &#8220;Spatial Resolution of Magnetometer and Gravimeter Imaging Networks&#8221;<br />
Portable Network Graphics (PNG) &#8211; 78.39 kB &#8211; 04/07/2019 at 22:59</p>
<p style="padding-left: 40px;">Spatial Resolution of a Network of Sensors using Signals at the Speed of Light and Gravity.xlsx<br />
This is the spreadsheet used in the Video &#8220;Spatial Resolution of Magnetometer and Gravimeter Imaging Networks&#8221; You can open it in Excel or google Sheets. If you change the sampling rate, the top uses a standard WGS 84 ellipsoid to estimate the global surface coverage at that sampling rate. If you look at the bottom portion, it calculates the number of 3d &#8220;spots&#8221; there will be in the region between the earth&#8217;s surface and 1000 km out. If you want a different search area, change the height. Don&#8217;t forget the height is in meters!!! 🙂<br />
sheet &#8211; 12.87 kB &#8211; 04/07/2019 at 22:47</p>
<p>&nbsp;</p>
```

## Markdown reading copy (derived by pandoc; not exact, see the HTML body above)

**Low Cost, Time-of-Flight Gravimeter Arrays**

<https://hackaday.io/project/164550-low-cost-time-of-flight-gravimeter-arrays>

------------------------------------------------------------------------

**More information posted at ResearchGate on 3 axis gravimeters**\
RichardCollins • 07/19/2022 at 17:15 • 0 comments

My main "job" is the Internet Foundation, so I am constantly monitoring global issues, methods and activities on the Internet. But I have a heart for research groups and gravitational noise detector arrays. A group of people started following me on ResearchGate.

Just so you can see what others are doing with gravitational sensors "for real", here is a link to my notes on ResearchGate titled

Solar System Gravimetry and Gravitational Engineering\
<https://www.researchgate.net/project/Solar-System-Gravimetry-and-Gravitational-Engineering>

------------------------------------------------------------------------

**Piezoelectric film and fiber, Three Axis, High Sampling Rate Gravimeters for Imaging Arrays**\
RichardCollins • 02/24/2022 at 00:32 • 1 comment

I have not posted updates here for a while, but I work on this continually. The latest possible technology that I will be trying to adapt is related to piezoelectric films and piezoelectric fibers. I have seen several efforts to use piezo disks, but not these films. As I am reading the history of these materials and devices, particularly polyvinyliden fluoride polymers -- <https://en.wikipedia.org/wiki/Polyvinylidene_fluoride> it goes back about 50 years.

There are many related topics that make this messy, and lots of people grabbing after money. Too much marketing and high priced things.

"piezo film", "piezoelectric film", "PVDF film", "PVDF energy harvesting", "piezoelectric energy harvesters", "piezoelectric nanogenerators", "piezoelectric polymers", and many more.

("piezoelectric film" OR "piezo film") ("gravimeter" OR "accelerometer") has close to 60,000 entry points. Many of them false leads or hype.

These films, mounted along X Y Z axes with some fairly simple electronics for interface -- plus some sophisticated algorithms for noise classification, management and reporting -- should be able to beat the MEMS gravimeters (hyped up MEMS accelerometers sensitive enough to track the sun and moon, and -- at high time of flight sampling rates -- all kinds of imagine of masses. My target is to map the interior of the moon, but lots of things found looking for how to do it.

The main reason I am excited about these films is they can support up to Gsps (samples per second) or GHz data streams for time of flight. The key issue I realized many years ago is the need to use time of flight (gravity has exactly the same speed as light) for locating, characterizing and calibrating sources. Once a source of gravitational (or electromagnetic) "noise" has been identified, it is no longer "noise" but a "signal" that can be used as a reference source. Since the natural thing it so find the strong noises first, that means many earth and solar system gravitational reference sources. The strongest is NOT earthquakes. But rather atmospheric density fluctuations and flows. The reason they are "good" sources, is they can be independently verified by lidar and many 3D imaging methods now. Same with ocean waves and currents. And subsurface imaging of seismic waves.

I have been learning how to design chips and PCBs. How to order and manufacture test devices. I have always known the data engineering and statistical side of the problem.

I measured the speed of gravity about 20 years ago. I hope to get a device that any kid in high school or college or on their own, can build and use with readily available tools. I have many of Arduino type processors, Raspberry Pi, Jetson, Ryzen and Intel devices for the data handling. 95 % of the problem is collecting and processing the data streams.

"It is not hard, just tedious". I don't know how much 7312347343\*434388234377234 might be, but it is not hard to get an exact answer -- just tedious to work out by hand. This problem is now "gravitational engineering". Nothing really much unknown, just tedious working out of tedious details.

------------------------------------------------------------------------

**Gravitational Sensor Requirements and Applications, Magnetic Flux Quantum**\
RichardCollins • 01/08/2021 at 15:31 • 0 comments

I have spent the last year going over possible technologies and methods. My criteria for the gravitational imaging network is

Three axes : so that each sensor can determine direction. Each axis of the signal is very precise. Fitting a one dimensional signal is ambiguous. Fitting three orthogonal axes signals at once is very precise. A three axis gravimeter can be as precise or more precise than a GPS station. And you can solve for the orientation of the sensor. We are not to where someone walking around can use it like a gravitational compass, but I think in the future that will be possible. I started out just trying to track the sun an moon precisely. But in the last 17 years I have learned a few things.

High Sampling Rate: So that arrays of sensors can correlate and solve for direction of the source. Higher data rates mean more samples and data to characterize and study the source. Higher rates over time mean a wide range of single pixel and super-resolution and correlation techniques can be applied.

Arrays: From the beginning, I knew that the current sensors are crude, and the gravitational signals are mixed in with magnetic, thermal, seismic, acoustic, and many sources of noise. But even though the signals move at the speed of light and gravity at a million samples per second, each microsecond sample is 299.8 meters. At a Giga samples per second that is 0.2998 meters or 29.98 centimeters.

I spent much of the last couple of decades trying to find sensors that are sensitive to gravity, to magnetic and electromagnetic fields. My intention is to then correlate to global "magnetic" and "electric" and "acoustic" and "gravitational" and "thermal" sensor networks and then use statistical methods to sort out and calibrate all the signals. Most of the noise is a mixture of radiation field (particularly thermal radiation), low frequency magnetic and electric, and many many natural and man made sources of electromagnetic noise. The movements of air (remember we are looking at things at Msps and Gsps so all the acoustic and ultrasonic events and air movements are there in principle.

An earthquake is not an instantaneous explosion. Rather it is the movement of mass in one area that causes movement to spread out in a pretty well known, and "model-able" way. The surface waves are fairly obvious. Cubic voxels that only held air get filled with soil and rock and water. Later they get filled with air again. Those seismic surface waves and interior wave are tracked precisely by thousands of sensitive and daily more integrated sensor networks. So the gravitational potential changes with time can be calculated. That travels out at the speed of light, and the signal gradient (the acceleration field) at sensor locations is reliable and can be used to learn more about the mass distributions, speeds and volumes and locations.

The electron is a wonderful tool. It has electric charge so it responds to electric fields, It has magnetic moment so that it responds to changing magnetic fields and gradients. It has mass, so it responds to change in the gravitational potential and its gradients. I have come to treat the gravitational and electromagnetic fields as one field. And I can use the properties and behaviors of electrons to sort out and quantify the contributions from each field to motions and orientations of single electrons, and groups of electrons. The atoms and molecules and particles and gluons and states of matter and the vacuum are there as a backdrop.

I am spending more and more time looking at and organizing information related to "single electron" and "single photon" devices. These seem rather wonderful that people are getting down to that level of precisions. But I finally understood where to put the "magnetic flux quantum".

If you ask, what is the energy of a photon whose frequency is 1 Hertz, in electron Volts, you get your answer by multiplying by Planck's Constant, then dividing by the elementary charge. That is 6.62607015 x 10\^-34 Joules/Hertz time 1 Hertz divided by 1.602176634 x 10\^-19 Joules/ElectronVolt to get 2 times 2.067833848 x 10\^-15 ElectronVolts.

I wrote it this way because h/e is the energy of a 1 Hertz photon. And that is twice the numeric value for the magnetic flux quantum. So you can think of a 1 Hertz photon as a pair of bound magnetic flux quantums at least in terms of the energy the photon carries. Now this is not perfect, but a good way for me to thing about the energy density and flows associated with the gravitational field and electromagnetic field. I like the magnetic flux quantum as a unit of energy, because most of the sensors for gravity are down in the nano, pico, femto, atto and smaller scales. nano meters per second squared for sun and moon signals on the earths surface. Pico and femto meters per second squared for earthquakes and tracking planets. and find details of parcels of air or currents and waves in oceans.

I am probably going to run out of space on Hackaday.io It is hard for me to work where I control the colors and layouts.

------------------------------------------------------------------------

**Low Cost Gravimeter Video 1 -- My first interference picture and thoughts​**\
05/01/2019 at 11:31 • 0 comments

Here is a video of my first interference ring. It is a 10 for \$4.99 mini laser diode at 650 nm, two AA batteries taped together with a brass nail taped on one end and the laser diode wires to the +/- on the other end. The diode is laying on a book. I have two 2″ round mirrors (50 for \$10.99). The laser hits the edge of the first one, bounced back and hits the one closer to the laser, then goes off and hits a piece of white paper about a foot away, The two mirrors are about 5 cm apart. I have a \$39.99 1600x1200x30 fps Crosstour sports cam that can be plugged in as a webcam, sitting a few inches from the screen. The first dark ring is about 1 centimeter (cm) across. I am using APowerSoft Screen Pro to record the video. \[ For the next video, I have Javascript/html program that I wrote to read the camera frames and collect statistics, display various pictures of the camera stream, and try to determine what all this wonderful data can be used for. I have to try to use if for monitoring the pendulum, but I just love the statistics for their own right.\]

Oh, I have four 1 inch round magnets for a dollar, and a pack of 12 for a dollar half inch paper binding clips. I clip the clip on the mirror, squeeze the wires and remove them, stick the mirror and clip on the magnet. My table happens to be a wrought iron outdoor table so they stick, but they are heavy enough to sit on a table. I had to learn to touch the mirror and only move the magnets carefully. I will measure the angles and restrictions for getting this image because it took me a couple of hours to wrap my head around what it was doing. Finally, I have a stack of sticky notes blocking the laser beams from hitting the screen, so the camera is not washed out. The lights are out, except for the computer screens. Looking forward to seeing what I can do with the data stream. Will put a picture and diagram. Will record some data and play a bit. I have other things I am doing, but will try to do more later today or tonight.

Low Cost Gravimeter Video 1 My first interference picture and my thoughts\
274 views May 1, 2019\
<https://youtu.be/MlOMWAa6jik>

------------------------------------------------------------------------

**Finally a foothold to: What is gravity? -- Draft**\
04/29/2019 at 00:30 • 0 comments

What tiny particle with MassY makes up an ideal gas at ordinary temperatures where the average speed is the speed of light?

In gases, hydrogen is faster than oxygen. An electron is way faster than hydrogen but nowhere near the speed of light. If you have done this yourself, you know how complicated it is to choose a relation between kT and the kinetic energy. For some reason, I tried simply, kT = MassY \* C\^2 for zero Celsius, which is 273.15 Kelvin.

MassY = BoltzmannsConstant \* 273.15/ SpeedOfLight\^2

MassY = 4.196072E-38 kg

So I have a particle that moves at the speed of light, interacts with electrons of the same force as gravity, and can coexist with ordinary matter. On average this "particle" has about one 20 milionth the mass of an electron.

So I know there is a sea of something, that acts in many ways like an ideal gas of tiny particles much smaller than the electron. It is in equilibrium with matter and the electromagnetic field .

The energy density of the gravitational field is given by g\^2/(8\*pi\*G) and for g = 9.80665 m/s2 has a value of 5.733E10 Joules/m3. The magnetic energy density is B\^2/\*2\*MagneticConstant) so the equivalent magnetic field would be 380.12 Tesla, and g and B would be related

B = g \* \[ 38.70832 Tesla/(m/s2) \]

The energy density divided by c\^2 gives the mass density. = 6.379618E-7 kg/m3

times the molar volume (22.413962E-3 moles/m3, reduces that to one mole, assuming an ideal gas

= 1.4299253E-8 kg/mole

divide by Avagodro's number to get mass of the particle

= 2.3743044 E-32 kg = ElectronMass/38.36654

So we are in the general ball park, but still do not know the mechanism.

My impression is this could be electromagnetic, and for most particles their electric and magnetic properties are effectively cancelled by interaction with close particles. It seems to be mostly the electrons that are affected in the receiving body. So rare emissions, electron reception, and photon and electron exchange. Quite complex, no wonder.

Richard Collins, The Internet Foundation

------------------------------------------------------------------------

**More Measurement and positioning techniques at sub-nanometer resolution**\
04/21/2019 at 22:27 • 0 comments

I am reviewing laser measurement techniques at nanometer resolution. I need to go beyond that, but wanted to be sure I have a good foundation. This article is helpful:

"A review of nanometer resolution position sensors: Operation and performance"\
Andrew J. Fleming at

<https://pdfs.semanticscholar.org/a4e5/72ca05d17881c875767f6fd848a222365390.pdf>

It includes many low cost methods, and encourages the use of statistical measures that cannot be gamed or spun for marketing purposes. My interest is on the "interferometer" and "encoder" categories, since the sensors need to be insensitive to magnet fields. When he wrote this in 2013, the sampling rate was in the kilosamples per second (ksps) range. Now the same methods can use Msps and Gsps low cost solutions.

\[ "capacitive positions sensors" "nanometer" \] and \[ non contact "atomic force" "nanometer" \] yield many useful efforts, but much reported is heavy on potential markets and dreams, then practical low cost commodity sensors you and I can use.

I definitely need to look more at piezo devices and linear motors. If my pendulum starts to swing I need to get out of the way, then track closer and closer as it settles down.

A LOT of these things are the end result of people pushing older amplifier and ADC technologies, and they are about a thousand times more expensive than the new ones. But I cannot ignore anything. I wish there were a way to help all the older instrument makers to upgrade. There are still a lot of older instruments that do not use embedded processors, data sharing, modeling or statistics at all.

This one at <http://www.lionprecision.com/capacitive-sensors/> seems well reasoned and helpful, but one glance at the photos, and I know it is well beyond my meager budget. They do mention "Simple capacitive sensors, such as those used in inexpensive proximity switches or elevator touch switches, are simple devices and in their most basic form could be designed in a high school electronics class. ", so I am going to be reading "Capacitive Sensor Operation and Optimization (How Capacitive Sensors Work and How to Use Them Effectively)" at <http://www.lionprecision.com/tech-library/technotes/cap-0020-sensor-theory.html> to learn from a master craftsman.

Got to run. I am reading so much my sight keeps going out. Wish I had some help.

------------------------------------------------------------------------

**Monitoring still smaller masses for a gravimeter -- atoms, electrons, photons**\
04/21/2019 at 20:20 • 0 comments

The mass of the object being monitored keeps shrinking. The old seismometers had big masses on a spring, or supported by a wire and able to swing. But as electronic techniques make the measurement of position faster, smaller and more precise, the big masses are stil useful.

That is why I am trying to instrument a simple pendulum with precise sensors.

But follow the thought all the way down.

The "atom interferometers" make use of the fact that the wavelength for a particle is h/mv, where h is Planck's constant , m is the mass of the particle, and v is the velocity of the particle. The larger the mass of the particle being used, the smaller the wavelength.

h = 6.626070040E-34 Joules/Hertz

But other than some experiments with atom interferometer chips, the cost and complexity of the "atom" methods seems difficult to implement. I will keep looking, but will it is hard to find something I can adapt during this short period of this contest. Oh, most of the "quantum" experiments with Bose Einstein condensates, including some superconducting configurations can be treated as simple atom methods.

My note here goes to still smaller particles, the electrons. These are used in large quantities in our current (pun intended) devices. We store them in our capacitors, move them from place to place, modulate them, and find them generally fairly useful

But we have not (so far as I have found yet) used the fact they have mass that is sensitive to gravitational potential (time dilation effects), and gravitational potential gradients (acceleration and velocity effects). The atom interferometers make use of well studied internal states of atoms and molecules to manipulate and monitor them for use in sensing. But there are very very specific interactions of electrons that can as well.

I do not like the term "spin spin", because it doesn't tell me what is happening or what I can do with it. I like the term "permanent magnetic dipole interaction". I will put up with "hyperfine interaction" when it is applied to interactions of magnetic dipoles, magnetic quadupoles or any combination of Schrodinger states of atoms, molecules or particles. If it can be represented as a "particle" whose field has multipoles, and these interact, I would say "multipole interactions".

So I am looking at all the electron magnetic dipole interactions to see which phenomena might be "hacked" to make a low cost, small, precise gravimeter.

One magnetic dipole interaction I have used for a long time is electron-electron magnetic dipole binding, where two electrons bind magnetically to form a stable pair. I think that is the basis of supeconductivity generally, but I am trying to stay on track to solve this gravimeter problem in time. I am pretty sure the same thing is going on with proton-proton magnetic dipole binding in neutron stars and everyday nuclei here on earth. I use magnetic dipole binding to estimate nuclear reactions where particles with permanent magnetic dipoles bind with nuclear energies. Sorry, just reminding myself of all the pathways I have investigated over the years. I want one to help me here.

So in a radio receiver, the fluctuations in the voltage of the electrons in a capacitor are related to "kT". But part of that signal is gravity, part is the earth's magnetic field, part seismic, part human noise, and part kinetic fluctuations and phonons in the parts. We distinguish "kT" in resistors, but it is just the same mix of signals coming through the potentials affecting particular devices in our circuits called resistors. I tried to use a "kT" sensor (Johnson noise) sensor recently, but so far inconclusive, because you have to measure "everything" to sort out the source of the noise.

So, in parallel, I am gathering data from magnetometer arrays, seismometer arrays, gravimeter arrays, VLF ELF ULF and all frequencies of electromagnetic sources, power system noise --- any signal that is coming in from anywhere to affect the pendulum, and the electronics.

So, perhaps, my "pendulum" is any oscillator. Maybe electrons in a capacitor, or the specific collection of electrons in a resistor. Or electrons in a coil. It has to be big and unique enough to track with current (pun intended) technology, but low cost and easy to adapt.

I am not forgetting photons in ring lasers either. The Sagnac effect is very useful. It is just so expensive still. I will check if anyone has hacked the fiber ring laser interferometer for gravimetry. Maybe I need to check rotation as well. 🙂

Sorry for all the speciallized terms. But that is how people keep track of the phenomena and capabilities of these kinds of devices and processes.

So sorting out all the possibilities and how things work, is helpful. I just hope I can focus to get this particular device working soon.

------------------------------------------------------------------------

**Trying Optical Feedback Interferometer/Interference Sensors**\
04/21/2019 at 19:33 • 0 comments

Ben Krasnow has uncovered a simple method for laser measurement. It will take some effort to convert it to a convenient tool, but he gave enough instructions to do that. Here is his video:

<https://www.youtube.com/watch?v=MUdro-6u2Zg> -- "Laser diode self-mixing: Range-finding and sub-micron vibration measurement."

He found some laser diodes that have an integrated "internal monitor photodiode" with feedback. The feedback signal is what he is tracking. You get "interference" because the reflected wave timing matches the timing of the outgoing wave. So you should be able to get the same effect with an on purpose emitter and receiver pair.

I checked just now, and I think this "Self-mixing laser diode vibrometer December 2002" at <https://www.researchgate.net/publication/228874101_Self-mixing_laser_diode_vibrometer> is the same approach.

Looking more deeply, this paper 2004 "Self-Mixing Laser Diode Velocimetry: Application to Vibration and Velocity Measurement" by Lorenzo Scalise, Yanguang Yu, Guido Giuliani at <http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.474.4663&rep=rep1&type=pdf> explains "

"Laser Doppler velocimetry and laser Doppler vibrometry are well-known measurement techniques widely used for the precise remote measurement of the velocity of fluids, and for accurate measurement of the displacement, velocity and acceleration of solid objects. With these types of instruments, it is possible to measure the velocity and displacement of the target surface, simply by using a light beam."

So there is a rich source of useful techniques -- once you know to google "velocimetry" "laser" and "internal monitor photodiode".

Still further checking find "Microcantilever Displacement Measurement Using a Mechanically Modulated Optical Feedback Interferometer" at <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4970047/> By 2016 they have broadened the concept from piezo to cantilever, and cleared up that it is an optical feedback loop.

Finally, "Optical feedback interferometry" today has over 10,000 results for the exact phrase.

[https://www.google.com/search?q="Optical+feedback+interferometry"](https://www.google.com/search?q=%22Optical+feedback+interferometry%22)

Now to find one to adapt to my problem and move on. I just need a data stream.

------------------------------------------------------------------------

**Gravitational Potential Type Detectors**\
04/11/2019 at 17:05 • 0 comments

This project's immediate goal is low cost acceleration field measurement and imaging techniques.

But the gravitational potential changes the rate of clocks, nuclear and chemical processes, at the surface of the earth -- particularly, because of the changing distances and orientations of the sun, moon, earth and many things on earth. These "direct potential" instruments derive from resonance measurement on the electronic and magnetic states of atoms -- cesium and rubidum as a start -- for use as precise atomic clocks. As such they found the that clocks do change their rate at rest because of the absolute value of the gravitational potential (the acceleration is just the gradient of this potential), and can be "inverted" to report on the potential itself.

Mossbauer effect (very precise accounting for recoil energies during state changes in atoms and molecules with narrow linewidths) can be used to measure the gravitational redshift, which depends on an integral of the potential between two points. His innovation was to find materials where the lattice surrounding the emitting (and absorbing) atoms (molecules) could absorb the recoil energy on the timescale in which the state change occurs. That is difficult because finding and characterizing materials to have precise atomic and nuclear properties is hard for bulk materials.

With laser tools and fast ADCs and computing, it should be possible to use a wide variety of paired emissions and absorptions where the recoil can be tracked, accounted for, and compensated for. There should be cyclotron versions and microwave plasma versions as well. I am reviewing all those methods and possibilities, and will report later, or as I have updates.

The importance of the gravitational potential detectors, is there are broad classes of instruments and experiments being proposed, just started, or going on, sensitive enough that they need to account for (1) earth tides, (2) small variation in station location, (3) changes in the rates of atomic and molecular rates, frequencies, and energies due to the changing potential due to the sun and moon relative to the station. The earth itself is changing shape, and its potential changes are tracked by the International Center for Global Gravity Field Models (ICGEM), <http://icgem.gfz-potsdam.de>, along with its temporal variations.

This last affects many Bose Einstein condensate, quantum, superfluid, plasma and nuclear experiments. I am trying to lay out the general rules, but my advice is that if you are saying "nano" and starting to whisper "pico" and "femto" and "atto", you need to check your local gravitational potential and acceleration field "weather report". 🙂

Now it is a general rule of thumb, that any system that has to account for these types of changes, can invert their models for correction to become reporting nodes in a global network of sensors. Sensor monitoring the positions of the sun and moon, and the shape and gravitational events on the surface of the earth and in the solar system. So if someone's G experiment is giving them fairly wide variation from place to place, and time to time, it might well be they have not accounted for the sun, moon and earth portions of the potential and its gradient.

I do not know exactly how the signal is imitated and travels from where the change is made, to "direct potential" or gradient sensors. For a pendulum swinging nearby, used as a reference source, or just keeping video tracking and identification senors on poles of the nearby highway to identify them and correlate with gravity signals. Or using 3D video and imaging to get the shape of the ocean to calculate its gravity signal at your site. All of these are quite complex. Easy to do, but with noise and careful work required. The signals travel at the speed of (light and gravity) so you need to sample at rates appropriate to your needs. If you want to use a gravity array to image ocean waves, it might need to be 1 cubic centimeter. Is that possible? Before all these new technologies, and the price of sophisticated measurement dropping, I might have said it will be decades. But now maybe it will be much quicker.

------------------------------------------------------------------------

**Glasgow MEMS Gravimeter making progress**\
04/11/2019 at 01:29 • 0 comments

This MEMS gravimeter at the University of Glasgow uses an interesting "optical shadow" detector. And they have added tilt and temperature monitoring and compensation. They still have not calibrated all three axis, nor are they doing routine sun moon calibration, but seem to be making progress.

A High Stability Optical Shadow Sensor with Applications for Precision Accelerometers

<https://arxiv.org/pdf/1711.01253.pdf>

<https://arxiv.org/abs/1711.01253>

Field tests of a portable MEMS gravimeter

<http://eprints.gla.ac.uk/151688/1/151688.pdf>

------------------------------------------------------------------------

**MagQuest \$1.2 Million Dollar Contest to Improve Global Magnetic Measurements**\
04/07/2019 at 23:19 • 0 comments

The National Geospatial-Intelligence Agency is looking for people to find novel approaches to gathering and utilizing magnetic data in conjunction with their development and support of the World Magnetic Model (WMM). They rely heavily on ths European Space Agency "Swarm" of satellites to measure and calibrate the World Magnetic Model. But they would like to use sensor data fusion to improve and verify the space-based sensor network. So anything is fair game.

Personally I think they should at least upgrade the existing magnetic networks with decent ADCs, continous high sensitivity monitoring arrays, and get their Internet data sharing down to current practices at least.

<https://www.magquest.com/>

Here is what they say about the WMM: "The WMM is embedded in thousands of systems. More than a billion smartphone users depend on the WMM to point them in the right direction when they use mobile navigation apps. Drivers rely on the WMM to power the compasses in their cars. The WMM is also critical for military and commercial uses around the world. Among other applications, it supports navigation and attitude determination for submarines, satellites, and aircraft, while also informing operational logistics like the numbering of runways."

So they have an existing user base, but are not collecting ground truth from them apparently. If you could hack the cell phone to provide ground truth, or plug millions of low cost sensors into Internet so they can be used to constrain the solutions when they try to build their model, it will help them with their current plans. And, presumeably pay for you to continue to help them.

But it might be that there are other ways to provide better solutions to the fundamental problems and needs of their clients. Perhaps there are better ways to solve for orientation and location using existing GPS, or by upgrading selected cell phones. Or by letting people put in local nodes to provide very precise updates on magnetic field variations. I can think of about 30 things to try. But, my main concern is they also upgrade sampling rates so whatever sensors are created or upgraded, can be used for magnetic time of flight imaging arrays.

------------------------------------------------------------------------

**Video: "Spatial Resolution of Magnetometer and Gravimeter Imaging Arrays**\
04/07/2019 at 22:44 • 0 comments

I made a video that you might find interesting, titled "Spatial Resolution of Magnetometer and Gravimeter Imaging Arrays". I talk about ways to hack existing gravimeters, seismometers, and magnetometers by adding sensors and ADCs so you can chop the incoming signal (light and gravity and magnetic fields are all coming in at the speed of light and gravity) in time, and use that to narrow down where the source event is in space. Using networks and correlating data from many sensors, you can narrow down which specific volume element is involved.

I did some simple calculations to clarify my ideas, using sound cards and inexpensive ADCs as examples. I talk about localizing earthquake seismic waves, but the same considerations should apply to the magnetometer networke --- IF they can sample at high enough rates to get the spatial resolution where you can begin to image and localize magnetic events.

<https://www.youtube.com/watch?v=JwNTwxgAJkM>

------------------------------------------------------------------------

<https://hackaday.io/project/164550/files>

G.CAN.00.VHZ.2013.001.00.00.04.569-2013.031.23.59.54.569.diff.jpg\
This is a sample of what the signal looks like from the Z (vertical) axis of a broadband seismometer in Cantley Canada. Again, only a linear regression is needed. The other two axes are similar, though horizontal accelerations tend to be a bit more noisy for different reasons.\
JPEG Image -- 89.09 kB -- 08/22/2019 at 03:57

Bandung Indonesia Sample Calibration Spreadsheet Image ba000100.ggp.png\
This is what the "sun moon" signal looks like from one month of minute readings from the superconducting gravimeter at Bandung Indonesia. You can see some earthquake activity (seismic jiggling of the detector). The pink is the calculated Newtonian tidal gravity. The blue is the station reading. The black is the residual which is mostly from atmospheric density variations. The R squared (R2) is 0.996357. The a and b are offset and multiplier from the linear regression. The offset is related to the level of helium. And the multiplier is related to the local (pretty consistent) Love number which your can find related to "earth tides".\
Portable Network Graphics (PNG) -- 209.77 kB -- 08/22/2019 at 03:47

First Interference Ring Setup.jpg\
This is a picture of the setup used for the "first interference ring" setup. The batteries and laser diode at the bottom, the two mirrors, the screen, camera and postit note to block the direct beam. The laser is pointing to the right edge of the farther mirror, the beam bounced back toward the bottom, hits the right edge of the mirror closest to the bottom, then boes to the right edge of the yellow postits. The scattered bean goes across the full space between the yellow postits and the camera. It is probably the front surface reflection, but I don't know for sure yet.\
JPEG Image -- 2.70 MB -- 05/01/2019 at 13:42

Gravimeter Images.png\
These are some of the images you might encounter when you are looking for analog sensors that will give you gravitimeter data streams. Laser and magnetic levitation, pyrolytic levitation, the signals and someones measurement of them. High eigenmodes of non contact atomic force cantilevers. Ocean waves and natural sources of gravitational change.\
Portable Network Graphics (PNG) -- 740.68 kB -- 04/11/2019 at 16:39

Magnetometer and Gravimeter Networks Image 2.png\
These is the second diagram from the video "Spatial Resolution of Magnetometer and Gravimeter Imaging Networks"\
Portable Network Graphics (PNG) -- 61.42 kB -- 04/07/2019 at 23:00

Magnetometer and Gravimeter Networks Image 1.png\
These is the first diagram from the video "Spatial Resolution of Magnetometer and Gravimeter Imaging Networks"\
Portable Network Graphics (PNG) -- 78.39 kB -- 04/07/2019 at 22:59

Spatial Resolution of a Network of Sensors using Signals at the Speed of Light and Gravity.xlsx\
This is the spreadsheet used in the Video "Spatial Resolution of Magnetometer and Gravimeter Imaging Networks" You can open it in Excel or google Sheets. If you change the sampling rate, the top uses a standard WGS 84 ellipsoid to estimate the global surface coverage at that sampling rate. If you look at the bottom portion, it calculates the number of 3d "spots" there will be in the region between the earth's surface and 1000 km out. If you want a different search area, change the height. Don't forget the height is in meters!!! 🙂\
sheet -- 12.87 kB -- 04/07/2019 at 22:47
