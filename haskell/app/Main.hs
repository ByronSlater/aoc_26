{-# LANGUAGE ExistentialQuantification #-}
{-# LANGUAGE ImportQualifiedPost #-}

module Main (main) where

import Control.Monad (when)
import Day01 qualified
import Day02 qualified
import Day03 qualified
import Day04 qualified
import Day05 qualified
import Day06 qualified
import Day07 qualified
import Day08 qualified
import Day09 qualified
import Day10 qualified
import Day11 qualified
import Day12 qualified
import System.Environment (getArgs)
import System.Exit (die)
import Text.Read (readMaybe)

data Day
  = forall parsed result1 result2.
      (Show result1, Show result2) =>
      Day
      (String -> parsed)
      (parsed -> result1)
      (parsed -> result2)

main :: IO ()
main = do
  args <- getArgs
  case args of
    [dayArg, partArg, mode] -> run dayArg partArg mode
    _ -> die "Usage: cabal run aoc -- DAY PART MODE (PART: 1|2, MODE: test|solve)"

run :: String -> String -> String -> IO ()
run dayArg partArg mode = do
  day <-
    maybe
      (die "DAY must be a number from 1 to 12")
      pure
      (readMaybe dayArg :: Maybe Int)
  part <-
    maybe
      (die "PART must be 1 or 2")
      pure
      (readMaybe partArg :: Maybe Int)

  when (day < 1 || day > 12) $ die "Day must be between 1 and 12"
  when (part /= 1 && part /= 2) $ die "Part must be 1 or 2"
  when (mode /= "test" && mode /= "solve") $ die "Mode must be test or solve"

  let directory = "day_" ++ show day
      inputName = if mode == "test" then "test.txt" else directory ++ ".txt"
      inputPath = directory ++ "/" ++ inputName
  dayDefinition <-
    maybe
      (die ("No solution registered for day " ++ show day))
      pure
      (daySolvers day)
  input <- readFile inputPath
  putStrLn (runSolver part dayDefinition input)

runSolver :: Int -> Day -> String -> String
runSolver part (Day parse part1 part2) input =
  let parsedInput = parse input
   in if part == 1
        then show (part1 parsedInput)
        else show (part2 parsedInput)

daySolvers :: Int -> Maybe Day
daySolvers day =
  case day of
    1 -> Just (Day Day01.parse Day01.part1 Day01.part2)
    2 -> Just (Day Day02.parse Day02.part1 Day02.part2)
    3 -> Just (Day Day03.parse Day03.part1 Day03.part2)
    4 -> Just (Day Day04.parse Day04.part1 Day04.part2)
    5 -> Just (Day Day05.parse Day05.part1 Day05.part2)
    6 -> Just (Day Day06.parse Day06.part1 Day06.part2)
    7 -> Just (Day Day07.parse Day07.part1 Day07.part2)
    8 -> Just (Day Day08.parse Day08.part1 Day08.part2)
    9 -> Just (Day Day09.parse Day09.part1 Day09.part2)
    10 -> Just (Day Day10.parse Day10.part1 Day10.part2)
    11 -> Just (Day Day11.parse Day11.part1 Day11.part2)
    12 -> Just (Day Day12.parse Day12.part1 Day12.part2)
    _ -> Nothing
