// "Christmas Around the World": data for the text-only fluency kit.
// Level 3 is the original passage (one paragraph, so no pageBreak: the phrase-cued text fits on one page).
// " / " marks a short pause and " // " the end of a sentence (shown only on the phrase-cued page).
const STORY = {
  title: 'Christmas Around the World',

  l1: {
    title: 'Christmas Fun',
    paras: [
      'Lots of kids have fun at Christmas. But kids in each land do not all do the same things!',
      'In the United States, kids hang up socks. On Christmas Eve, Santa fills them with gifts.',
      'In France, kids set out shoes. Pere Noel fills them with sweets.',
      'In the Philippines, a lot of people hang up a big star. It is made of bamboo and paper.',
      'In Australia, it is hot at Christmas! Kids and their families go to the beach. They swim and have fun in the sun.',
      'In Italy, kids walk around and sing songs for the people next door. Then they get cash to buy gifts!',
      'Lots of kids get gifts on December 25. But some kids get gifts on a day in January.',
      'How do you have fun on a holiday?',
    ],
    questions: [
      'What do kids in France set out?',
      'What do people in the Philippines hang up?',
      'Why can kids in Australia swim at Christmas?',
      'What do kids in Italy do for the people next door?',
      'Which way to have fun would you like best? Why?',
    ],
  },

  l2: {
    title: 'Christmas Around the World',
    chunk: ['hol|i|day', 'cel|e|brate', 'Phil|ip|pines', 'Aus|tral|ia', 'neigh|bor|hood'],
    paras: [
      'Christmas is a holiday that people celebrate all over the world. But people in each country have different ways to celebrate.',
      'In the United States and Canada, people hang stockings by the chimney. On Christmas Eve, Santa Claus fills them with treats.',
      'In France, children put their shoes out. Pere Noel, or Father Christmas, fills them with sweets.',
      'In the Philippines, many people decorate with a special lantern. It is shaped like a star. It is made of bamboo and paper.',
      'In Australia, Christmas comes in the summer! Friends and family meet at the beach to celebrate.',
      'In Italy, children walk around the neighborhood. They sing songs for their neighbors. Then the neighbors give them money to buy presents!',
      'Most countries celebrate Christmas on December 25th. But some people celebrate on a day in January.',
    ],
  },

  l3: {
    title: 'Christmas Around the World',
    paras: [
      'Even though Christmas is a holiday / that is celebrated all over the world, / people have different traditions / and ways of celebrating / in each country. // In the United States and Canada, / people hang stockings on the chimney / for Santa Claus to fill with treats / on Christmas Eve. // In other countries, / like France, / children put their shoes out / for Pere Noel (Father Christmas) / to fill with sweets. // In the Philippines, / many people like to decorate / with a special star shaped lantern / made out of bamboo and paper. // In Australia, / it is summertime during Christmas, / so many friends and family / gather for celebrations / on the beach. // In Italy, / children walk around the neighborhood / to sing songs for their neighbors / and are given money / to buy presents! // Many countries celebrate Christmas / on December 25th each year, / but some people celebrate / on a day in January instead. //',
    ],
  },

  questions: [
    'What do people in the Philippines decorate with?',
    'In what country do children leave their shoes out?',
    'What do children do for their neighbors in Italy?',
    'Would you like to have a celebration on the beach? Why or why not?',
    'What other holiday tradition can you think of that is like what kids do in Italy?',
  ],

  wordBox: [
    ['tradition', 'Something a family or group does again and again, like on a holiday.'],
    ['stocking', 'A long sock that is hung up for treats.'],
    ['chimney', 'The tall pipe on a roof that lets out smoke from a fireplace.'],
    ['Christmas Eve', 'The night before Christmas.'],
    ['Pere Noel', 'The name for Father Christmas (Santa) in France.'],
    ['lantern', 'A light with a cover around it.'],
    ['bamboo', 'A tall, strong plant with a hollow stem.'],
    ['summertime', 'In Australia, December is in the summer, so it is hot!'],
    ['neighborhood', 'The streets and homes near where you live.'],
    ['December 25th', 'The day most people celebrate Christmas.'],
  ],

  warm: {
    steps: [
      ['Short vowel<br>words',      ['hot', 'sun', 'big']],
      ['More short<br>vowels',      ['set', 'fun', 'get', 'lot']],
      ['Blends',                    ['swim', 'gifts', 'star', 'treats']],
      ['Digraphs<br>sh • ch • ng',  ['shoes', 'each', 'sing', 'songs']],
      ['Endings',                   ['hangs', 'stockings', 'given', 'presents']],
      ['Chunk it!',                 ['hol|i|day', 'lan|tern', 'bam|boo', 'Can|a|da']],
      ['Power<br>words',            ['tra|di|tions', 'cel|e|brate', 'Phil|ip|pines']],
    ],
    phrases: [
      ['shoes', 'their shoes', 'put their shoes out', 'Children put', 'their shoes out.'],
      ['beach', 'the beach', 'on the beach', 'Families gather', 'on the beach.'],
      ['songs', 'sing songs', 'sing songs for neighbors', 'Children walk around', 'to sing songs.'],
    ],
    tap: 'h-o-t → hot',
    chunk: 'hol • i • day',
  },

  power: [
    ['traditions', 'tra • di • tions', 'Things a family or group does again and again.', '“…people have different traditions…”'],
    ['celebrate', 'cel • e • brate', 'To do something fun for a special day.', '“Many countries celebrate Christmas on December 25th…”'],
    ['holiday', 'hol • i • day', 'A special day when people celebrate.', '“…Christmas is a holiday that is celebrated all over the world…”'],
    ['different', 'dif • fer • ent', 'Not the same.', '“…people have different traditions and ways of celebrating…”'],
    ['country', 'coun • try', 'A land with its own people and leaders, like France or Italy.', '“…ways of celebrating in each country.”'],
    ['decorate', 'dec • o • rate', 'To make a place look pretty or special.', '“…many people like to decorate with a special star shaped lantern…”'],
    ['gather', 'gath • er', 'To come together in one place.', '“…friends and family gather for celebrations on the beach.”'],
    ['neighbors', 'neigh • bors', 'People who live near you.', '“…to sing songs for their neighbors…”'],
  ],

  home: {
    intro: 'This week we are reading <b>Christmas Around the World</b>, a short nonfiction text about the different ways people celebrate in different countries.',
    kind: 'text',
    cvcEx: 'hot',
    boxName: 'Words from Around the World',
    bonus: 'Read the plain ★★★ text out loud like a tour guide on a trip around the world! Then tell your grown-up about a holiday tradition you like.',
  },
};
