module Day01 (parse, part1, part2) where

import Data.Function (on)
import Data.List (group, sort, sortBy)
import Data.Ord (comparing)

parse :: String -> [Int]
parse = map read . lines

part1 :: [Int] -> String
part1 ids = show $ foldr ((*) . fst) 1 (take 3 sortedCounts)
 where
  counts = map (\g -> (head g, length g)) (group (sort ids))
  sortedCounts = sortBy (compare `on` negate . snd) counts

part2 :: [Int] -> String
part2 ids = show $ foldr ((*) . fst) 1 (take 3 (sortBy (compare `on` snd) (map (\g -> (head g, length g)) (group (sort ids)))))
