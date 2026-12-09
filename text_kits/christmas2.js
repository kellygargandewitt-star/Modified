// "Christmas Around the World" (week 2, the longer version about foods and traditions): data for the text-only fluency kit.
// Level 3 is the original passage. " / " marks a short pause and " // " the end of a sentence (phrase-cued page only).
const STORY = {
  title: 'Christmas Around the World (Week 2)',

  // ★ is a black-and-white comic: 1-2 short decodable sentences a panel. Art is in art_christmas2.js.
  art: 'art_christmas2.js',
  l1: {
    title: 'Christmas Fun',
    comic: {
      know: ['Christmas', 'Santa', 'France', 'Philippines', 'Australia', 'Italy', 'star', 'cake', 'chocolate'],
      panels: [
        ['intro',    '',            'It is Christmas! Kids have fun.'],
        ['sock',     'U.S.',        'Sam has a red sock. Sam and Mom hang it up.'],
        ['snack',    'U.S.',        'Sam sets out milk and a snack. It is for Santa!'],
        ['yule',     'France',      'In France, a big log is lit. It is hot!'],
        ['logcake',  'France',      'Then the kids get a log cake. Yum!'],
        ['parol',    'Philippines', 'Kim and Dad hang a big star. It is lit up!'],
        ['allnight', 'Philippines', 'Kim did not nap at all! The kids had fun.'],
        ['sand',     'Australia',   'In Australia, it is hot. Ben and Mom sit in the sun.'],
        ['swim',     'Australia',   'Ben can swim. Then Ben gets a fish dish!'],
        ['sing',     'Italy',       'In Italy, Tom and Liv sing a song. The man is glad!'],
        ['cocoa',    'Italy',       'Then Tom and Liv sip hot chocolate. Yum!'],
      ],
    },
    questions: [
      'What did Sam set out for Santa?',
      'What is lit in France?',
      'What did Kim and Dad hang up?',
      'Why can Ben swim at Christmas?',
      'What did Tom and Liv sip?',
    ],
  },

  l2: {
    title: 'Christmas Around the World',
    chunk: ['tra|di|tion', 'Phil|ip|pines', 'pa|rol', 'pan|et|to|ne', 'choc|o|late'],
    paras: [
      'Christmas is a holiday that people celebrate all over the world. Each country has its own special traditions.',
      'In the United States and Canada, people hang stockings for Santa Claus to fill with treats. Kids leave out milk and cookies in case Santa gets hungry. On Christmas Day, many families eat turkey or ham, with pie for dessert.',
      'In France, children put their shoes out for Pere Noel to fill with sweets. On Christmas Eve, families burn a yule log made of cherry wood. The Christmas feast may have turkey, goose, and lobster. For dessert, they eat a chocolate cake shaped like a log.',
      'In the Philippines, people hang a parol. It is a star lantern made of bamboo and colored paper. Many people stay up all night on Christmas Eve! They make roasted pig, rice cakes, and fruit salad for the friends who stop by.',
      'In Australia, it is summer at Christmas. Families gather on the beach and eat seafood, like fish, prawns, and lobster.',
      'In Italy, children play pipes and sing songs for their neighbors. Then they get money to buy presents! On Christmas Eve, families eat fish but no meat. They have a fruity cake called panettone with hot chocolate.',
    ],
  },

  l3: {
    title: 'Christmas Around the World',
    pageBreak: 3,
    paras: [
      'Even though Christmas is a holiday / that is celebrated all over the world, / people celebrate in different ways, / with unique traditions / in each country. //',
      'In the United States and Canada, / people hang stockings on the chimney / for Santa Claus to fill with treats / on Christmas Eve. // Kids like to leave milk and cookies / out for Santa / in case he gets hungry / when he stops by / to fill the stockings / and leave presents under the tree. // A traditional Christmas Day meal / might include turkey or ham / with cranberry sauce, / and pies for dessert. //',
      'In other countries, / like France, / children put their shoes out / for Pere Noel (Father Christmas) / to fill with sweets. // A yule log, / made out of cherry wood, / is brought in to the house / and usually burned / along with candles / all night long / on Christmas Eve. // A big feast is served on Christmas, / which may include turkey, / goose, / oysters, / and lobsters. // For dessert, / a chocolate sponge cake log / is usually eaten. //',
      'In the Philippines, / one important tradition is the parol, / which is a bamboo pole / with a lighted star lantern on it. // Traditionally / it is made from bamboo strips / and colored paper. // Many people stay up all night / on Christmas Eve / until Christmas Day / celebrating! // Most households / have several dishes ready / such as roasted pig, / rice cakes, / and fruit salad / because family, / friends, / and neighbors / stop by to visit / all night long. //',
      'In Australia, / it is summertime during Christmas, / so many friends and family / gather for celebrations / on the beach. // A common Christmas meal / is full of seafood: / fish, / prawns, / and lobsters. //',
      'In Italy, / children walk around the neighborhood / playing shepherds pipes / and singing songs for their neighbors / and are given money / to buy presents! // It’s common on Christmas Eve / to eat many types of fish, / but no meat. // They enjoy a special cake / called panettone, / which is like a dry fruity sponge cake, / along with a cup of hot chocolate! //',
    ],
  },

  // The questions from the original worksheet.
  qIntro: 'Use crayons or colored pencils to underline your evidence in the text. Then circle words or phrases that gave you a clue.',
  questions: [
    'What is one difference between Christmas in France and the U.S.?',
    'What is a parol?',
    'What do people in the Philippines do all night on Christmas Eve?',
    'Why do people have beach celebrations for Christmas in Australia?',
    'What is a typical Christmas dessert in Italy?',
    'What other holiday tradition can you think of that is similar to what kids do in Italy?',
    'Would you like to celebrate Christmas on the beach? Why or why not?',
  ],

  // The same questions, chunked for students who need more support (★ page).
  chunkQs: [
    { q: 'What is one difference / between Christmas in France / and the U.S.?', color: 'blue',
      help: [['difference', 'how two things are not the same']], look: ['France', 'United States'],
      frame: 'In the U.S., kids hang ____ for Santa.<br>In France, kids put out their ____.', pick: ['shoes', 'stockings', 'presents'] },
    { q: 'What / is a parol?', color: 'red',
      look: ['parol'],
      frame: 'A parol is a bamboo pole with a ____ on it.', pick: ['star lantern', 'yule log', 'cake'] },
    { q: 'What do people in the Philippines / do all night / on Christmas Eve?', color: 'green',
      look: ['Philippines', 'all night'],
      frame: 'They stay up all night ____.<br>Family, friends, and neighbors ____.', pick: ['celebrating', 'stop by to visit', 'go to the beach'] },
    { q: 'Why do people have beach celebrations / for Christmas / in Australia?', color: 'orange',
      help: [['celebrations', 'parties']], look: ['Australia', 'beach'],
      frame: 'It is ____ in Australia at Christmas, so people go to the beach.', pick: ['summertime', 'cold', 'night'] },
    { q: 'What is a typical / Christmas dessert / in Italy?', color: 'purple',
      help: [['typical', 'usual'], ['dessert', 'a sweet food after a meal']], look: ['Italy', 'cake'],
      frame: 'A typical dessert in Italy is ____.<br>It is like a dry, fruity ____.', pick: ['panettone', 'sponge cake', 'fish'] },
    { q: 'What other holiday tradition / can you think of / that is similar / to what kids do in Italy?', color: 'yellow',
      help: [['similar', 'almost the same']], look: ['Italy', 'sing songs'],
      frame: 'In Italy, kids sing songs for their neighbors.<br>This is like ____.', pick: ['caroling', 'trick-or-treating', 'my own idea'] },
    { q: 'Would you like / to celebrate Christmas / on the beach? / Why or why not?',  color: 'any color',
      frame: 'I <b>would</b> / <b>would not</b> (circle one) like to celebrate on the beach<br>because ____.' },
  ],
  chunkQsPerPage: 4,
  chunkEnd: '<b>Clue hunt:</b> Go back to the text. Circle 2 words or phrases that helped you answer.<br>I circled: ________________________ and ________________________',

  wordBox: [
    ['yule log', 'A big log burned in the fireplace at Christmas.'],
    ['feast', 'A very big, special meal.'],
    ['oysters', 'Sea animals with a hard shell that people eat.'],
    ['parol', 'A star lantern on a bamboo pole, from the Philippines.'],
    ['households', 'The families who live in each home.'],
    ['prawns', 'Sea animals like big shrimp.'],
    ['shepherds pipes', 'Small flutes, like the ones shepherds used to play.'],
    ['panettone', 'A tall Italian cake with dried fruit in it.'],
  ],

  warm: {
    steps: [
      ['Short vowel<br>words',      ['ham', 'pig', 'log']],
      ['More short<br>vowels',      ['fun', 'hot', 'cup', 'sun']],
      ['Blends',                    ['stops', 'strips', 'prawns', 'fruit']],
      ['Digraphs<br>sh • ch • ck',  ['fish', 'shoes', 'cherry', 'stockings']],
      ['Endings',                   ['candles', 'roasted', 'lighted', 'households']],
      ['Chunk it!',                 ['tur|key', 'lob|ster', 'des|sert', 'can|dles']],
      ['Power<br>words',            ['tra|di|tion|al', 'cel|e|brat|ing', 'pan|et|to|ne']],
    ],
    phrases: [
      ['milk', 'milk and cookies', 'leave milk and cookies', 'Kids like to leave', 'milk and cookies out.'],
      ['night', 'all night', 'all night long', 'Many people stay up', 'all night long.'],
      ['chocolate', 'hot chocolate', 'a cup of hot chocolate', 'They enjoy cake', 'with hot chocolate!'],
    ],
    tap: 'h-a-m → ham',
    chunk: 'tur • key',
  },

  power: [
    ['unique', 'u • nique', 'One of a kind. Not like any other.', '“…with unique traditions in each country.”'],
    ['traditional', 'tra • di • tion • al', 'Done the same way for a long time.', '“A traditional Christmas Day meal…”'],
    ['include', 'in • clude', 'To have something as one of the parts.', '“…might include turkey or ham…”'],
    ['feast', 'feast', 'A very big, special meal.', '“A big feast is served on Christmas…”'],
    ['dessert', 'des • sert', 'A sweet food eaten after a meal.', '“For dessert, a chocolate sponge cake log is usually eaten.”'],
    ['important', 'im • por • tant', 'Matters a lot.', '“…one important tradition is the parol…”'],
    ['several', 'sev • er • al', 'More than two, but not a lot.', '“Most households have several dishes ready…”'],
    ['common', 'com • mon', 'Happens a lot. Many people do it.', '“A common Christmas meal is full of seafood…”'],
  ],

  home: {
    intro: 'This week we are reading a longer version of <b>Christmas Around the World</b>. It tells about the special foods and traditions families enjoy in different countries.',
    kind: 'text',
    cvcEx: 'ham',
    boxName: 'Holiday Words & Foods',
    bonus: 'Read the plain ★★★ text like a chef on a cooking show! Then tell your grown-up which country’s meal you would most like to try.',
  },
};
