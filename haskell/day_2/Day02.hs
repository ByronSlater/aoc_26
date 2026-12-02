{-# LANGUAGE ImportQualifiedPost #-}

module Day02 (parse, part1, part2) where

import Data.Char (isSpace)
import Data.List (elemIndex, sortBy)
import Data.Map (Map)
import Data.Map qualified as Map
import Data.Maybe (fromMaybe)
import Data.Ord (comparing)

colors :: String
colors = cycle "roygbv"

-- precompute the distance one letter to the next in a nested map
distances :: Map Char (Map Char Int)
distances =
  Map.fromList
    [ ( colors !! i
      , Map.fromList
          [(colors !! (i + j), j) | j <- [1 .. 6]]
      )
    | i <- [0 .. 5]
    ]

parse :: String -> String
parse s = 'r' : filter (not . isSpace) s

part1 :: String -> Int
part1 s = sum $ zipWith (\x y -> (distances Map.! x) Map.! y) s (drop 1 s)

part2 :: String -> Int
part2 inp = sum $ zipWith (\x y -> (distances Map.! x) Map.! y) s (drop 1 s)
 where
  s = sortBy (comparing getOrder) inp
  getOrder c = fromMaybe (-1) (elemIndex c "rvbgyo")
