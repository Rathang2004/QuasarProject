Approach and Thought Process:

Upon looking at the data the first thing I knew was to convert the channel units to all be the same. 
ECG was in uV and EEG was in mV. Since we have only 2 ECG channels I went ahead and multiplied their
corresponding numbers with 1000 so the other channels can be the same. Next, thing that I tackled was 
normalization. Since all of these values have to be on 1 graph the ECG channels max number is far greater
than EEG channels, so I normalized and brought all the numbers in the -1 to 1 scale, this way all the channels,
can be presented on the graph. I decided to ignore the end values like Triggers, OfFset, and even CM as it wasn't a channel. Then my plan was to graph all these values in different colors. This showed me that the graph was really messy so I decided to optimize by adding selectors in the legend to only display the lines on the graph selected. Last optimizaition I planned was, adding a zoom and range feature. Right now the graph has a lot of spikes and hard to differentiate some of them, instead I added a slider that will not only pan to specific areas
of the graph but it will show a zoomed in version of the graph in that section. Overall this makes it easier for medical professionals to anaylze the graph. In terms of scalability I added everything in one graph rather than different graphs due to the number of channels and easy comparision that can be done in one graph.

In the future + AI Usage:

Something I would like to add in the future is, instead of clicking on the legend you can click on checkboxes to display the specific graphs, this will make it easier for users to understand the feature. Additionally, I was planning on add features to download and export the graph at any point whether the user is zoomed in or viewing multiple graphs etc. Another feature that I can add but not really needed due to the slider is zooming in the graph at a particular point using my mouse alone rather than relying on slider and slider can just act as graph filtering

I hadn't used Plotly before so I used AI to learn more about Plotly's functions and how to add sliders, hovermap, and etc. 
Additionally I used AI to understand what ECG and EEG graphs are, so I have a better understanding of the channels and the values.