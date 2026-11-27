# 2942. Find Words Containing Character
# Time: O(n * m) | Space: O(n) for the result (n words, m = max word length)
# Walk the words with their indexes and collect the index of every word
# that contains x.

# @param {String[]} words
# @param {Character} x
# @return {Integer[]}
def find_words_containing(words, x)
  result = []
  words.each_with_index do |w, i|
    if w.include?(x)
      result.push(i)
    end
  end
  result
end